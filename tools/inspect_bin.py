#!/usr/bin/env python3
"""Soi nhanh một file nhị phân lạ để đoán định dạng.

In ra: kích thước, magic/header (hex), nén zlib hay không, các số uint32 đầu
file (thường là số lượng mục / offset), và các chuỗi đọc được (ASCII, UTF-8, UTF-16LE).

Ví dụ:
    python tools/inspect_bin.py work/PCSE00919/original/localization/english.loc
    python tools/inspect_bin.py file.loc --strings 50 --min-len 4
"""
from __future__ import annotations

import argparse
import re
import struct
import sys
import zlib
from pathlib import Path


def hexdump(data: bytes, start: int = 0, length: int = 128) -> str:
    lines = []
    for off in range(start, min(start + length, len(data)), 16):
        chunk = data[off:off + 16]
        hx = " ".join(f"{b:02x}" for b in chunk)
        asc = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        lines.append(f"{off:08x}  {hx:<47}  {asc}")
    return "\n".join(lines)


def try_zlib(data: bytes) -> bytes | None:
    for off in (0, 4, 8, 12, 16):
        if len(data) > off + 2 and data[off] == 0x78 and data[off + 1] in (0x01, 0x5E, 0x9C, 0xDA):
            try:
                out = zlib.decompress(data[off:])
                print(f"* Có vẻ nén zlib từ offset {off}: giải nén được {len(out)} byte")
                return out
            except zlib.error:
                pass
    return None


def header_ints(data: bytes, count: int = 8) -> None:
    n = min(count, len(data) // 4)
    le = struct.unpack_from(f"<{n}I", data)
    print("uint32 little-endian đầu file:")
    for i, v in enumerate(le):
        hints = []
        if 0 < v < len(data):
            hints.append("có thể là offset/kích thước")
        if v == len(data):
            hints.append("= kích thước file")
        if v == len(data) - 4 * (i + 1):
            hints.append("= phần còn lại sau trường này")
        print(f"  [{i * 4:#06x}] {v:>12}  {v:#010x}  {'; '.join(hints)}")


def find_strings(data: bytes, min_len: int) -> list[tuple[int, str, str]]:
    found = []
    for m in re.finditer(rb"(?:[\x20-\x7e]|[\xc2-\xf4][\x80-\xbf]{1,3}){%d,}" % min_len, data):
        try:
            found.append((m.start(), "utf8", m.group().decode("utf-8")))
        except UnicodeDecodeError:
            pass
    for m in re.finditer(rb"(?:[\x20-\x7e]\x00){%d,}" % min_len, data):
        found.append((m.start(), "utf16le", m.group().decode("utf-16-le")))
    return sorted(found)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=Path)
    ap.add_argument("--bytes", type=int, default=128, help="Số byte hexdump đầu file")
    ap.add_argument("--strings", type=int, default=30, help="Số chuỗi tối đa in ra")
    ap.add_argument("--min-len", type=int, default=5)
    args = ap.parse_args(argv)

    data = args.file.read_bytes()
    print(f"File: {args.file}  ({len(data)} byte)")
    print(f"Magic: {data[:8]!r}")
    print(hexdump(data, 0, args.bytes))
    print()

    inner = try_zlib(data)
    if inner is not None:
        print("Phân tích nội dung đã giải nén:")
        data = inner
        print(hexdump(data, 0, args.bytes))
        print()

    if len(data) >= 4:
        header_ints(data)
        print()

    strings = find_strings(data, args.min_len)
    kinds = {k for _, k, _ in strings}
    print(f"Tìm thấy {len(strings)} chuỗi ({', '.join(sorted(kinds)) or 'không có'}). {args.strings} chuỗi đầu:")
    for off, kind, s in strings[:args.strings]:
        print(f"  {off:08x} {kind:<7} {s[:100]!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
