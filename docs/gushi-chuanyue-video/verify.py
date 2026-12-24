#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""T3 古诗穿越 5 段分镜脚本自检（唯一验收标准）。

断言（对照 T3 任务书）：
  ① 8 文件存在：README.md / storyboard.md / assets/README.md / 5 段 prompt
  ② 每段 prompt 含该段诗文全文逐字 substring（原文以任务书为准，勿凭记忆）
  ③ 每段含「图1」「图2」绑定与「不能共用同一张脸」「服装」一致性关键词
  ④ 每段 6 个镜头时间戳正则解析后首尾相接覆盖 0–45s
  ⑤ 5 段诗文与任务书逐字一致（下方 POEMS 即任务书原文转录，含标点）

附加忠实性检查：前两句/后两句以「」逐字出现、诗人见面台词、课堂通用台词。

用法：
  python3.11 verify.py          # 全量验收
  python3.11 verify.py --seg 1  # 只查第 1 段（按段落盘时用）
退出码：0=全 PASS，1=有 FAIL。
"""
import argparse
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

# 诗文逐字转录自 T3 任务书（「生处」「翠」「潋滟」「空蒙」易错，勿凭记忆改写）
POEMS = {
    1: ("山行", "唐·杜牧",
        "远上寒山石径斜，白云生处有人家。停车坐爱枫林晚，霜叶红于二月花。"),
    2: ("望天门山", "唐·李白",
        "天门中断楚江开，碧水东流至此回。两岸青山相对出，孤帆一片日边来。"),
    3: ("饮湖上初晴后雨", "宋·苏轼",
        "水光潋滟晴方好，山色空蒙雨亦奇。欲把西湖比西子，淡妆浓抹总相宜。"),
    4: ("望洞庭", "唐·刘禹锡",
        "湖光秋月两相和，潭面无风镜未磨。遥望洞庭山水翠，白银盘里一青螺。"),
    5: ("夜书所见", "宋·叶绍翁",
        "萧萧梧叶送寒声，江上秋风动客情。知有儿童挑促织，夜深篱落一灯明。"),
}

SEG_FILES = {
    1: "segments/seg-01-shan-xing.txt",
    2: "segments/seg-02-wang-tianmen-shan.txt",
    3: "segments/seg-03-yin-hu-shang-chu-qing-hou-yu.txt",
    4: "segments/seg-04-wang-dongting.txt",
    5: "segments/seg-05-ye-shu-suo-jian.txt",
}

MEETING_LINES = {
    1: "吾乃杜牧。小友，可愿与我同赏这秋山枫林？",
    2: "吾乃李白。小友，看这天门中断、碧水东流！",
    3: "吾乃苏轼。小友，这西湖晴雨皆奇，与我同赏。",
    4: "吾乃刘禹锡。小友，看这洞庭月色，白银盘里一青螺。",
    5: "吾乃叶绍翁。小友，夜深了，看那篱落一灯明。",
}

COMMON_LINES = [
    "同学们，今天我们学一首古诗。",
    "后会有期。",
    "背得真好！",
]

CONSISTENCY_KEYWORDS = ["图1", "图2", "不能共用同一张脸", "服装"]

# 镜头时间戳格式：镜头N（mm:ss–mm:ss），全角括号 + en-dash
SHOT_RE = re.compile(r"镜头([1-6])（(\d{2}):(\d{2})–(\d{2}):(\d{2})）")
EXPECTED_SPANS = [(0, 7), (7, 11), (11, 18), (18, 34), (34, 39), (39, 45)]

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    line = f"[{'PASS' if ok else 'FAIL'}] {name}"
    if detail:
        line += f" — {detail}"
    print(line)


def check_segment(n):
    title, author, poem = POEMS[n]
    label = f"seg-{n:02d}《{title}》{author}"
    path = BASE / SEG_FILES[n]
    if not path.is_file():
        check(f"{label} prompt 文件存在", False, str(path))
        return
    text = path.read_text(encoding="utf-8")
    check(f"{label} prompt 文件非空", len(text.strip()) > 0)

    # 断言②⑤：诗文全文逐字 substring（POEMS 为任务书原文）
    check(f"{label} 诗文全文逐字 substring（断言②⑤）", poem in text)

    # 断言③：参考绑定与一致性关键词
    for kw in CONSISTENCY_KEYWORDS:
        check(f"{label} 关键词「{kw}」（断言③）", kw in text)

    # 断言④：6 镜时间戳解析 + 首尾相接覆盖 0–45s
    shots = SHOT_RE.findall(text)
    nums_ok = len(shots) == 6 and [s[0] for s in shots] == ["1", "2", "3", "4", "5", "6"]
    check(f"{label} 6 个镜头时间戳可解析（断言④）", nums_ok, f"解析到 {len(shots)} 个镜头")
    if nums_ok:
        spans = [(int(a) * 60 + int(b), int(c) * 60 + int(d)) for _, a, b, c, d in shots]
        continuous = (
            spans[0][0] == 0
            and spans[-1][1] == 45
            and all(spans[i][1] == spans[i + 1][0] for i in range(5))
        )
        check(f"{label} 时间戳首尾相接覆盖 0–45s（断言④）", continuous, str(spans))
        check(f"{label} 时间戳与任务书 6 镜骨架一致", spans == EXPECTED_SPANS)

    # 附加忠实性：台词逐字（「」包裹）
    parts = poem.split("。")
    first, last = parts[0] + "。", parts[1] + "。"
    check(f"{label} 前两句以「」逐字出现", f"「{first}」" in text)
    n_last = text.count(f"「{last}」")
    check(f"{label} 后两句以「」出现≥3次（学生对/齐诵/梦醒背诵）", n_last >= 3, f"实际 {n_last} 次")
    check(f"{label} 诗人见面台词逐字", MEETING_LINES[n] in text)
    for line in COMMON_LINES:
        check(f"{label} 通用台词「{line}」", f"「{line}」" in text)


def main():
    parser = argparse.ArgumentParser(description="T3 古诗穿越分镜脚本自检")
    parser.add_argument("--seg", type=int, choices=range(1, 6), help="只检查指定段（1-5）")
    args = parser.parse_args()

    if args.seg:
        check_segment(args.seg)
    else:
        # 断言①：8 文件存在
        required = ["README.md", "storyboard.md", "assets/README.md"] + list(SEG_FILES.values())
        for rel in required:
            check(f"文件存在 {rel}（断言①）", (BASE / rel).is_file())
        for n in range(1, 6):
            check_segment(n)

    total = len(RESULTS)
    passed = sum(1 for _, ok in RESULTS if ok)
    failed = total - passed
    print(f"\n总计 {total} 项检查：PASS {passed}，FAIL {failed}")
    if failed:
        print("结论：FAIL")
        sys.exit(1)
    print("结论：全 PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()