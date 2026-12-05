#!/usr/bin/env python3
"""Audit dubbed segments: duration, median F0 (autocorrelation), RMS dBFS,
max internal silence (>=0.5s gaps between voiced regions).

Usage:
  python audit.py --dir 配音            # audits shot01.mp3, shot02.mp3, ... in the dir
  python audit.py --dir 配音 --out audit.json

Writes audit.json and durations.json into --dir.
Check the results against the SKILL.md self-audit standards:
- most segments' median F0 in one band (male 白桦 ~99-140 Hz)
- no segment with >1.5s internal silence
- loudness should be normalized to RMS -24 dBFS afterwards if it drifts
"""
import argparse, glob, json, os, re, subprocess
import numpy as np


def wav(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", "16000",
                        "-ac", "1", "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)


def median_f0(x, sr=16000):
    # 40ms frames, hop 20ms; autocorrelation pitch in 60-300 Hz
    frame, hop = int(sr * 0.04), int(sr * 0.02)
    f0s = []
    for i in range(0, len(x) - frame, hop):
        seg = x[i:i + frame].astype(np.float64)
        seg = seg - seg.mean()
        rms = np.sqrt((seg ** 2).mean())
        if rms < 0.01:
            continue
        seg = seg * np.hanning(len(seg))
        ac = np.correlate(seg, seg, mode="full")[len(seg) - 1:]
        ac = ac / (ac[0] + 1e-12)
        lo, hi = int(sr / 300), int(sr / 60)
        seg_ac = ac[lo:hi]
        peak = lo + int(np.argmax(seg_ac))
        if ac[peak] > 0.4:
            f0s.append(sr / peak)
    return float(np.median(f0s)) if f0s else 0.0


def max_silence(x, sr=16000):
    # energy per 20ms; silence = rms < 0.01 for >=0.5s, excluding head/tail trim
    hop = int(sr * 0.02)
    rms = np.array([np.sqrt((x[i:i + hop] ** 2).mean()) for i in range(0, len(x) - hop, hop)])
    silent = rms < 0.01
    best = cur = 0
    for s in silent:
        cur = cur + 1 if s else 0
        best = max(best, cur)
    return best * 0.02


def dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=noprint_wrappers=1:nokey=1", path],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def main():
    p = argparse.ArgumentParser(description="Audit dubbed segments")
    p.add_argument("--dir", required=True, help="directory with shotNN.mp3 files")
    p.add_argument("--out", default="", help="audit.json path (default: <dir>/audit.json)")
    args = p.parse_args()

    files = sorted(glob.glob(os.path.join(args.dir, "shot*.mp3")))
    files = [f for f in files if re.search(r"shot\d+\.mp3$", os.path.basename(f))]
    if not files:
        print(f"no shotNN.mp3 found in {args.dir}", flush=True)
        raise SystemExit(1)

    results = {}
    for path in files:
        n = int(re.search(r"shot(\d+)\.mp3$", os.path.basename(path)).group(1))
        x = wav(path)
        d = dur(path)
        rms_db = 20 * np.log10(np.sqrt((x.astype(np.float64) ** 2).mean()) + 1e-12)
        results[n] = {
            "duration": round(d, 3),
            "median_f0_hz": round(median_f0(x), 1),
            "rms_dbfs": round(float(rms_db), 1),
            "max_internal_silence_s": round(max_silence(x), 2),
        }
        print(n, results[n], flush=True)

    total = sum(v["duration"] for v in results.values())
    print("TOTAL", round(total, 2))
    f0s = [v["median_f0_hz"] for v in results.values() if v["median_f0_hz"] > 0]
    print("F0 median range:", min(f0s), "-", max(f0s),
          "overall median:", round(float(np.median(f0s)), 1))
    out = args.out or os.path.join(args.dir, "audit.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    with open(os.path.join(args.dir, "durations.json"), "w", encoding="utf-8") as f:
        json.dump({str(k): v["duration"] for k, v in results.items()}, f, indent=1)


if __name__ == "__main__":
    main()
