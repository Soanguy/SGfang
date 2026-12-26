#!/usr/bin/env python3
"""将 assets/SGfang-Regular.ttf 中修正后的指定字形复制到 SGfang.ttf。

用法：
    # 直接传入要更新的字符（空格、换行会被忽略）
    python3 scripts/update_glyphs.py 品用行学掘千曾阅段它追溯通尽关近西算泛德

    # 也可以从标准输入读取字符
    echo "品用行学掘" | python3 scripts/update_glyphs.py

    # 指定源字体/目标字体，或仅预览不写入
    python3 scripts/update_glyphs.py --source assets/SGfang-Regular.ttf --target SGfang.ttf 品用
    python3 scripts/update_glyphs.py --dry-run 品用

只复制指定字符对应的 glyf 字形（以及 hmtx，若目标字体也有 vmtx 则一并复制），
不会改动目标字体的其他字形、名称表或字体整体结构。
"""

from __future__ import annotations

import argparse
import copy
import os
import stat
import sys
import tempfile
import time
from pathlib import Path

try:
    from fontTools.ttLib import TTFont
except ImportError:
    sys.exit("缺少 fontTools，请先安装：python3 -m pip install fonttools")

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE = ROOT / "assets" / "SGfang-Regular.ttf"
DEFAULT_TARGET = ROOT / "SGfang.ttf"


def collect_chars(args_chars: list[str]) -> list[str]:
    """合并命令行参数/标准输入中的字符，去掉空白并去重（保持顺序）。"""
    if args_chars:
        raw = "".join(args_chars)
    else:
        if sys.stdin.isatty():
            print("请输入要更新的字符，然后按 Ctrl-D 结束：", file=sys.stderr)
        raw = sys.stdin.read()

    chars: list[str] = []
    seen: set[str] = set()
    for ch in raw:
        if ch.isspace() or ch in seen:
            continue
        seen.add(ch)
        chars.append(ch)

    if not chars:
        sys.exit(
            "错误：没有提供要更新的字符。示例：\n"
            "  python3 scripts/update_glyphs.py 品用行学"
        )
    return chars


def glyph_signature(font: TTFont, glyph_name: str):
    """提取用于比对的字形轮廓/指令信息。"""
    glyf = font["glyf"]
    glyph = glyf[glyph_name]
    program = getattr(glyph, "program", None)
    bytecode = program.getBytecode() if program is not None else b""

    if glyph.isComposite():
        components = tuple(
            (
                comp.glyphName,
                getattr(comp, "x", None),
                getattr(comp, "y", None),
                repr(getattr(comp, "transform", None)),
            )
            for comp in glyph.components
        )
        return ("composite", components, bytecode)

    if glyph.numberOfContours <= 0:
        return ("empty", glyph.numberOfContours, bytecode)

    return (
        "simple",
        glyph.numberOfContours,
        tuple(glyph.endPtsOfContours),
        tuple(map(tuple, glyph.coordinates)),
        tuple(glyph.flags),
        bytecode,
    )


def build_plan(src: TTFont, dst: TTFont, chars: list[str]):
    """根据字符建立 源字形名 -> 目标字形名 的复制计划并做前置校验。"""
    scmap = src.getBestCmap()
    dcmap = dst.getBestCmap()
    src_order = set(src.getGlyphOrder())
    dst_order = set(dst.getGlyphOrder())

    missing_src = [ch for ch in chars if ord(ch) not in scmap]
    missing_dst = [ch for ch in chars if ord(ch) not in dcmap]
    if missing_src:
        sys.exit(f"错误：源字体中缺少这些字符：{''.join(missing_src)}")
    if missing_dst:
        sys.exit(f"错误：目标字体中缺少这些字符：{''.join(missing_dst)}")

    plan: list[tuple[str, str, str]] = []
    for ch in chars:
        sname = scmap[ord(ch)]
        dname = dcmap[ord(ch)]
        if sname not in src_order:
            sys.exit(f"错误：源字体缺少字形 {sname}（字符 {ch}）")
        if dname not in dst_order:
            sys.exit(f"错误：目标字体缺少字形 {dname}（字符 {ch}）")

        glyph = src["glyf"][sname]
        if glyph.isComposite():
            missing_components = [
                comp.glyphName
                for comp in glyph.components
                if comp.glyphName not in dst_order
            ]
            if missing_components:
                sys.exit(
                    f"错误：字符 {ch} 是复合字形，但目标字体缺少组件："
                    f"{', '.join(missing_components)}"
                )
        plan.append((ch, sname, dname))
    return plan


def save_font(font: TTFont, target: Path) -> None:
    """先写临时文件再原子替换，保留权限并刷新为当前修改时间。"""
    st = target.stat()
    fd, tmp_name = tempfile.mkstemp(
        prefix=target.stem + ".", suffix=".ttf", dir=str(target.parent)
    )
    os.close(fd)
    try:
        font.save(tmp_name)
        os.chmod(tmp_name, stat.S_IMODE(st.st_mode))
        os.replace(tmp_name, target)
        os.utime(target, None)  # 确保 mtime 是当前时间
    finally:
        if os.path.exists(tmp_name):
            os.remove(tmp_name)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="将源字体中指定字符的字形复制到目标字体"
    )
    parser.add_argument(
        "chars",
        nargs="*",
        help="要更新的字符（可连写；省略时从标准输入读取）",
    )
    parser.add_argument(
        "--source",
        default=str(DEFAULT_SOURCE),
        help=f"修正后的源字体（默认：{DEFAULT_SOURCE}）",
    )
    parser.add_argument(
        "--target",
        default=str(DEFAULT_TARGET),
        help=f"要更新的目标字体（默认：{DEFAULT_TARGET}）",
    )
    parser.add_argument(
        "-n",
        "--dry-run",
        action="store_true",
        help="只检查并显示计划，不写入目标字体",
    )
    args = parser.parse_args()

    source = Path(args.source)
    target = Path(args.target)
    chars = collect_chars(args.chars)

    if not source.is_file():
        sys.exit(f"错误：找不到源字体：{source}")
    if not target.is_file():
        sys.exit(f"错误：找不到目标字体：{target}")

    src = TTFont(str(source))
    dst = TTFont(str(target))
    plan = build_plan(src, dst, chars)

    print(f"源字体：{source}")
    print(f"目标字体：{target}")
    print(f"更新字符（{len(plan)} 个）：{''.join(ch for ch, _, _ in plan)}")
    for ch, sname, dname in plan:
        print(f"  {ch}  U+{ord(ch):04X}  {sname} -> {dname}")

    if args.dry_run:
        print("dry-run：未写入任何文件。")
        return

    for _ch, sname, dname in plan:
        dst["glyf"][dname] = copy.deepcopy(src["glyf"][sname])
        dst["hmtx"].metrics[dname] = src["hmtx"].metrics[sname]
        if "vmtx" in dst and "vmtx" in src:
            dst["vmtx"].metrics[dname] = src["vmtx"].metrics[sname]

    save_font(dst, target)

    # 重新打开目标字体进行校验
    check = TTFont(str(target))
    check_cmap = check.getBestCmap()
    for ch, sname, _dname in plan:
        dname = check_cmap[ord(ch)]
        if glyph_signature(src, sname) != glyph_signature(check, dname):
            sys.exit(f"校验失败：字符 {ch}（{dname}）字形与源字体不一致")
        if check["hmtx"].metrics[dname] != src["hmtx"].metrics[sname]:
            sys.exit(f"校验失败：字符 {ch}（{dname}）hmtx 度量与源字体不一致")

    mtime = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(target.stat().st_mtime))
    print(f"完成：已更新 {len(plan)} 个字形，校验通过。")
    print(f"目标文件修改时间：{mtime}")


if __name__ == "__main__":
    main()
