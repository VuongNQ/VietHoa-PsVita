#!/usr/bin/env python3
"""Kiểm tra bitmap font (BMFont .fnt) còn thiếu ký tự tiếng Việt nào.

Hỗ trợ 3 dạng .fnt của BMFont: text, XML và nhị phân (phiên bản 3).

Ví dụ:
    python tools/check_font.py font.fnt
    python tools/check_font.py font.fnt --text games/darkest-dungeon/translation/*.xml
"""
from __future__ import annotations

import argparse
import re
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vietnamese import VIETNAMESE_EXTRA, VIETNAMESE_FULL  # noqa: E402


def parse_fnt(data: bytes) -> set[int]:
    """Trả về tập mã Unicode có trong font."""
    if data[:3] == b"BMF":
        return _parse_binary(data)
    text = data.decode("utf-8-sig", errors="replace").lstrip()
    if text.startswith("<"):
        root = ET.fromstring(text)
        return {int(c.get("id")) for c in root.iter("char")}
    return {int(m.group(1)) for m in re.finditer(r"^char\s+id=(\d+)", text, re.M)}


def _parse_binary(data: bytes) -> set[int]:
    if data[3] != 3:
        raise ValueError(f"Chỉ hỗ trợ BMFont nhị phân phiên bản 3, file này là {data[3]}")
    pos = 4
    ids: set[int] = set()
    while pos + 5 <= len(data):
        block_type = data[pos]
        size = struct.unpack_from("<I", data, pos + 1)[0]
        body = pos + 5
        if block_type == 4:  # chars: 20 byte mỗi ký tự, 4 byte đầu là id
            for off in range(body, body + size, 20):
                ids.add(struct.unpack_from("<I", data, off)[0])
        pos = body + size
    return ids


def chars_in_files(paths: list[Path]) -> set[str]:
    used: set[str] = set()
    for p in paths:
        used.update(p.read_text(encoding="utf-8", errors="replace"))
    return {c for c in used if c.isprintable()}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fnt", type=Path, help="File .fnt (BMFont text/XML/nhị phân)")
    ap.add_argument("--text", type=Path, nargs="*", default=[],
                    help="File bản dịch: kiểm tra mọi ký tự thực sự được dùng thay vì cả bảng tiếng Việt")
    args = ap.parse_args(argv)

    have = parse_fnt(args.fnt.read_bytes())
    if args.text:
        need = chars_in_files(args.text)
        label = "ký tự dùng trong bản dịch"
    else:
        need = set(VIETNAMESE_FULL)
        label = "ký tự tiếng Việt + ASCII"

    missing = sorted((c for c in need if ord(c) not in have), key=ord)
    print(f"Font có {len(have)} ký tự. Cần {len(need)} {label}.")
    if not missing:
        print("Đủ ký tự.")
        return 0
    viet = [c for c in missing if c in VIETNAMESE_EXTRA]
    other = [c for c in missing if c not in VIETNAMESE_EXTRA]
    print(f"Thiếu {len(missing)} ký tự:")
    if viet:
        print(f"  Tiếng Việt ({len(viet)}): {''.join(viet)}")
    if other:
        print(f"  Khác ({len(other)}): " + " ".join(f"{c!r}(U+{ord(c):04X})" for c in other))
    return 1


if __name__ == "__main__":
    sys.exit(main())
