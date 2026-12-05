#!/usr/bin/env python3
"""Build 字幕.srt + 字幕清单.md from texts.json, splits.json and durations.json.
Each segment is split into <=12-char screens; times split proportionally by
char count. The joined splits must reproduce the texts verbatim (asserted).

Usage:
  python make_srt.py --texts texts.json --splits splits.json \
      --durations 配音/durations.json --out-dir 配音

texts.json:  {"1": "第一镜口播。", ...}
splits.json: {"1": ["第一镜口播。"], "2": ["第二镜", "口播。"], ...} (each line <= 12 chars)
"""
import argparse, json, os


def fmt(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def main():
    p = argparse.ArgumentParser(description="Build subtitles from dubbing durations")
    p.add_argument("--texts", required=True)
    p.add_argument("--splits", required=True)
    p.add_argument("--durations", required=True)
    p.add_argument("--out-dir", required=True)
    args = p.parse_args()

    with open(args.texts, encoding="utf-8") as f:
        texts = {int(k): v for k, v in json.load(f).items()}
    with open(args.splits, encoding="utf-8") as f:
        splits = {int(k): v for k, v in json.load(f).items()}
    with open(args.durations, encoding="utf-8") as f:
        durations = {int(k): v for k, v in json.load(f).items()}

    # verify: joins reproduce the texts, every line <= 12 chars
    for n in sorted(texts):
        assert "".join(splits[n]) == texts[n], \
            f"shot{n} join mismatch: {''.join(splits[n])!r} vs {texts[n]!r}"
        for line in splits[n]:
            assert len(line) <= 12, f"shot{n} line too long ({len(line)}): {line!r}"

    entries = []
    t = 0.0
    for n in sorted(texts):
        d = durations[n]
        lines = splits[n]
        total_chars = sum(len(x) for x in lines)
        cur = t
        for i, line in enumerate(lines):
            share = d * len(line) / total_chars
            end = t + d if i == len(lines) - 1 else cur + share
            entries.append((n, cur, end, line))
            cur = end
        t += d

    os.makedirs(args.out_dir, exist_ok=True)
    with open(os.path.join(args.out_dir, "字幕.srt"), "w", encoding="utf-8") as f:
        for i, (n, s, e, line) in enumerate(entries, 1):
            f.write(f"{i}\n{fmt(s)} --> {fmt(e)}\n{line}\n\n")

    with open(os.path.join(args.out_dir, "字幕清单.md"), "w", encoding="utf-8") as f:
        f.write("# 字幕清单\n\n")
        f.write("时间轴按各段配音实际时长顺序拼接，总时长 %.2f 秒。单屏一行不超过 12 字。\n\n" % t)
        f.write("| # | 镜 | 起始 | 结束 | 字幕 |\n|---|---|---|---|---|\n")
        for i, (n, s, e, line) in enumerate(entries, 1):
            f.write(f"| {i} | {n} | {fmt(s)} | {fmt(e)} | {line} |\n")

    print("screens:", len(entries), "total:", round(t, 2), "s")
    print("last end:", fmt(entries[-1][2]))


if __name__ == "__main__":
    main()
