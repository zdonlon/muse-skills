#!/usr/bin/env python3
"""Tone check for one dubbed segment: print the F0 contour (Praat) so a
polyphone's tone can be verified by eye.

Usage:
  pip install praat-parselmouth
  python check_tone.py --file 配音/shot13.mp3 --start 5.5 --end 6.1

Prints time + F0 every 20ms for voiced frames in the window.
Expected shapes (Mandarin tones):
  1st tone (一声, e.g. 更 gēng / 夫 fū / 妻 qī / 声 shēng): flat, high
  2nd tone (二声, e.g. 前 qián): rising
  3rd tone (三声): dip then rise
  4th tone (四声, e.g. 世 shì / 信 xìn): steep fall
A 1st-tone syllable that falls steeply (e.g. 158 -> 113 Hz) was read as 4th
tone -- wrong, re-dub that segment. Note: sentence-final lowering can bend
a 1st tone down a little; a fall of ~40 Hz or more across one syllable is
the red flag, not a gentle drift.
"""
import argparse


def main():
    p = argparse.ArgumentParser(description="Print F0 contour for a time window")
    p.add_argument("--file", required=True)
    p.add_argument("--start", type=float, default=0.0)
    p.add_argument("--end", type=float, default=0.0,
                   help="0 = to the end of the file")
    args = p.parse_args()

    try:
        import parselmouth
    except ImportError:
        print("parselmouth is not installed. Run: pip install praat-parselmouth",
              file=sys.stderr)
        raise SystemExit(1)

    snd = parselmouth.Sound(args.file)
    total = snd.get_total_duration()
    end = args.end if args.end > 0 else total
    pitch = snd.to_pitch(time_step=0.02, pitch_floor=60, pitch_ceiling=300)
    t = args.start
    print(f"file: {args.file}  total {total:.2f}s  window {args.start:.2f}-{end:.2f}s")
    print("time_s  f0_hz")
    while t <= end:
        f0 = pitch.get_value_at_time(t)
        if f0 and f0 > 0:
            print(f"{t:.2f}  {f0:.0f}")
        t += 0.02


if __name__ == "__main__":
    import sys
    main()
