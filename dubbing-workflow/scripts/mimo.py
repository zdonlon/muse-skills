#!/usr/bin/env python3
"""MiMo TTS standalone helper (no Muse credential machinery).

Reads the API key from the MIMO_API_KEY environment variable
(or --api-key). Never hard-code the key in a file.

Models: mimo-v2.5-tts (preset), mimo-v2.5-tts-voicedesign, mimo-v2.5-tts-voiceclone
Endpoint: POST https://api.xiaomimimo.com/v1/chat/completions, header api-key
Messages: assistant = text to speak, user = instructions / voice description
mp3 non-streaming: choices[0].message.audio.data (base64)
wav streaming: stream:true, collect choices[0].delta.audio.data (pcm16), wrap WAV 24kHz/16bit/mono
"""
import argparse, base64, json, sys, os
import urllib.request, urllib.error

BASE = "https://api.xiaomimimo.com/v1/chat/completions"


def get_api_key(args):
    key = args.api_key or os.environ.get("MIMO_API_KEY", "")
    if not key:
        print("No API key. Set the MIMO_API_KEY environment variable, "
              "or pass --api-key. Get a key at https://platform.xiaomimimo.com",
              file=sys.stderr)
        raise SystemExit(2)
    return key


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify endpoint")


def call(payload, api_key):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        BASE, data=data,
        headers={"Content-Type": "application/json", "api-key": api_key},
        method="POST")
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=120) as resp:
            raw = resp.read()
            try:
                return json.loads(raw.decode()), raw
            except Exception:
                return None, raw
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="ignore")
        print(f"HTTP {e.code}: {body[:2000]}", file=sys.stderr)
        raise SystemExit(1)


def write_wav_pcm16(pcm_bytes, path):
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(24000)
        w.writeframes(pcm_bytes)


def main():
    p = argparse.ArgumentParser(description="MiMo TTS standalone helper")
    p.add_argument("--model", default="mimo-v2.5-tts-voicedesign")
    p.add_argument("--text", required=True)
    p.add_argument("--voice-description", default="")
    p.add_argument("--instructions", default="")
    p.add_argument("--voice", default="",
                   help="preset voice for mimo-v2.5-tts, e.g. 白桦 / 茉莉 / 冰糖 / 苏打")
    p.add_argument("--format", default="mp3", choices=["mp3", "wav"])
    p.add_argument("--output", required=True)
    p.add_argument("--api-key", default="",
                   help="MiMo API key (prefer the MIMO_API_KEY env var)")
    args = p.parse_args()
    api_key = get_api_key(args)

    user_content = args.voice_description or args.instructions
    messages = [{"role": "assistant", "content": args.text}]
    if user_content:
        messages.append({"role": "user", "content": user_content})

    payload = {
        "model": args.model,
        "messages": messages,
        "modalities": ["audio"],
        "audio": {"format": args.format},
    }
    # preset voice: audio.voice, voicedesign must NOT include audio.voice
    if args.model == "mimo-v2.5-tts" and args.voice:
        payload["audio"]["voice"] = args.voice

    if args.format == "wav":
        payload["stream"] = True
        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            BASE, data=data,
            headers={"Content-Type": "application/json", "api-key": api_key},
            method="POST")
        pcm = b""
        try:
            with urllib.request.build_opener(NoRedirect()).open(req, timeout=120) as resp:
                for line in resp:
                    line = line.decode(errors="ignore").strip()
                    if not line.startswith("data:"):
                        continue
                    chunk = line[5:].strip()
                    if chunk == "[DONE]":
                        break
                    try:
                        j = json.loads(chunk)
                    except Exception:
                        continue
                    delta = j.get("choices", [{}])[0].get("delta", {})
                    audio = delta.get("audio", {})
                    b64 = audio.get("data")
                    if b64:
                        pcm += base64.b64decode(b64)
        except urllib.error.HTTPError as e:
            print(f"HTTP {e.code}: {e.read().decode(errors='ignore')[:2000]}", file=sys.stderr)
            raise SystemExit(1)
        if not pcm:
            print("no audio data in stream, falling back to non-streaming", file=sys.stderr)
            payload.pop("stream", None)
            j, raw = call(payload, api_key)
            print(json.dumps(j, ensure_ascii=False)[:2000])
            raise SystemExit(1)
        write_wav_pcm16(pcm, args.output)
        print(json.dumps({"ok": True, "model": args.model, "file": args.output,
                          "bytes": len(pcm), "format": "wav"}, ensure_ascii=False))
        return

    # mp3 non-streaming
    j, raw = call(payload, api_key)
    if j is None:
        print("non-JSON response, len", len(raw), file=sys.stderr)
        raise SystemExit(1)
    try:
        audio_data = j["choices"][0]["message"]["audio"]["data"]
    except Exception:
        print("no audio in response: " + json.dumps(j, ensure_ascii=False)[:3000],
              file=sys.stderr)
        raise SystemExit(1)
    audio_bytes = base64.b64decode(audio_data)
    with open(args.output, "wb") as f:
        f.write(audio_bytes)
    print(json.dumps({"ok": True, "model": args.model, "file": args.output,
                      "bytes": len(audio_bytes), "format": args.format},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
