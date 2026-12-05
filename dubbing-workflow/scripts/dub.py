#!/usr/bin/env python3
"""Batch dubbing: synthesize one mp3 per shot from texts.json, using ONE fixed
preset voice for the whole film (MiMo mimo-v2.5-tts). Same instructions for
every segment. Texts are taken verbatim from texts.json, never edited.

Usage:
  python dub.py --texts texts.json --out 配音 --voice 白桦 --mimo mimo.py
  python dub.py --texts texts.json --out 配音 --voice 茉莉 --mimo mimo.py \
      --instructions "语速温和自然，句间稍作停顿，贴耳讲故事，不要赶"

texts.json format: {"1": "第一镜口播。", "2": "第二镜口播。", ...}
Writes shot01.mp3 ... shotNN.mp3 and durations.json into --out.
Segments that already exist (>8KB and >1s) are skipped; delete a segment's
mp3 to re-dub just that segment.
"""
import argparse, json, os, subprocess, sys, time


def dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=noprint_wrappers=1:nokey=1", path],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except Exception:
        return 0.0


def main():
    p = argparse.ArgumentParser(description="Batch dubbing with MiMo preset voice")
    p.add_argument("--texts", required=True, help="texts.json: {shot_number: text}")
    p.add_argument("--out", required=True, help="output directory for shotNN.mp3")
    p.add_argument("--voice", default="白桦",
                   help="preset voice: 白桦 (male narrator) / 茉莉 / 冰糖 (female)")
    p.add_argument("--instructions", default="语速温和自然，句间稍作停顿，贴耳讲故事，不要赶")
    p.add_argument("--mimo", default="mimo.py", help="path to the MiMo helper script")
    p.add_argument("--model", default="mimo-v2.5-tts")
    args = p.parse_args()

    with open(args.texts, encoding="utf-8") as f:
        texts = {int(k): v for k, v in json.load(f).items()}
    os.makedirs(args.out, exist_ok=True)
    mimo = os.path.abspath(args.mimo)

    results = {}
    for n in sorted(texts):
        out = os.path.join(args.out, f"shot{n:02d}.mp3")
        raw = os.path.join(args.out, f"shot{n:02d}-raw.mp3")
        if os.path.exists(out) and os.path.getsize(out) > 8000 and dur(out) > 1:
            print(f"shot{n:02d} exists {dur(out):.2f}s skip", flush=True)
            results[n] = dur(out)
            continue
        ok = False
        for attempt in range(3):
            r = subprocess.run([sys.executable, mimo, "--model", args.model,
                                "--voice", args.voice, "--instructions", args.instructions,
                                "--text", texts[n], "--format", "mp3", "--output", raw],
                               capture_output=True, text=True, timeout=180)
            if r.returncode == 0 and os.path.exists(raw) and os.path.getsize(raw) > 8000:
                # trim leading/trailing silence (keep max 0.15s pad)
                tmp = os.path.join(args.out, f"shot{n:02d}-trim.mp3")
                tr = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw,
                                     "-af", "silenceremove=start_periods=1:start_threshold=-45dB,"
                                            "areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                                     "-c:a", "libmp3lame", "-b:a", "128k", tmp],
                                    capture_output=True, text=True)
                if tr.returncode == 0 and os.path.exists(tmp) and os.path.getsize(tmp) > 8000:
                    os.replace(tmp, out)
                else:
                    os.replace(raw, out)
                ok = True
                break
            print(f"shot{n:02d} attempt {attempt+1} failed: {r.stderr[-400:]}", flush=True)
            time.sleep(3)
        if not ok:
            print(f"FAILED shot{n:02d}", flush=True)
            results[n] = 0
            continue
        if os.path.exists(raw):
            os.remove(raw)
        d = dur(out)
        results[n] = d
        print(f"shot{n:02d} done {d:.2f}s ({os.path.getsize(out)} bytes)", flush=True)

    print("TOTAL", round(sum(results.values()), 2))
    with open(os.path.join(args.out, "durations.json"), "w", encoding="utf-8") as f:
        json.dump({str(k): v for k, v in results.items()}, f, indent=1, ensure_ascii=False)
    print(json.dumps(results, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
