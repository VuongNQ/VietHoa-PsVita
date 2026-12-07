#!/usr/bin/env python3
"""Tạo bản patch rePatch từ thư mục game gốc và thư mục đã sửa.

So sánh hai thư mục, chép các file khác nhau hoặc mới vào
dist/rePatch/<TITLEID>/ (giữ nguyên đường dẫn) và nén thành zip.
Với --xdelta, tạo file .xdelta cho các file đã có trong bản gốc (cần xdelta3).

Ví dụ:
    python tools/make_patch.py work/PCSE00919/original work/PCSE00919/modified --titleid PCSE00919
"""
from __future__ import annotations

import argparse
import filecmp
import hashlib
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

TITLEID_RE = re.compile(r"^[A-Z]{4}\d{5}$")
# Không bao giờ đưa vào patch
SKIP_PARTS = {"sce_sys", "sce_pfs", ".DS_Store"}


def changed_files(original: Path, modified: Path) -> tuple[list[Path], list[Path]]:
    """Trả về (file đã sửa, file mới) dạng đường dẫn tương đối."""
    changed, added = [], []
    for f in sorted(modified.rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(modified)
        if SKIP_PARTS & set(rel.parts):
            continue
        orig = original / rel
        if not orig.exists():
            added.append(rel)
        elif not filecmp.cmp(orig, f, shallow=False):
            changed.append(rel)
    return changed, added


def sha1(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original", type=Path)
    ap.add_argument("modified", type=Path)
    ap.add_argument("--titleid", required=True, help="Ví dụ PCSE00919")
    ap.add_argument("--out", type=Path, default=Path("dist"))
    ap.add_argument("--xdelta", action="store_true", help="Xuất .xdelta thay vì chép nguyên file đã sửa")
    ap.add_argument("--no-zip", action="store_true")
    args = ap.parse_args(argv)

    if not TITLEID_RE.match(args.titleid):
        ap.error(f"TITLEID không hợp lệ: {args.titleid} (dạng PCSE00919)")
    for d in (args.original, args.modified):
        if not d.is_dir():
            ap.error(f"Không thấy thư mục: {d}")

    changed, added = changed_files(args.original, args.modified)
    if not changed and not added:
        print("Không có file nào thay đổi.")
        return 1

    root = args.out / "rePatch" / args.titleid
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)

    xdelta = shutil.which("xdelta3") if args.xdelta else None
    if args.xdelta and not xdelta:
        ap.error("Không tìm thấy xdelta3 (Mac: brew install xdelta)")

    manifest = []
    for rel in changed + added:
        src = args.modified / rel
        if xdelta and rel in changed:
            dst = root / (str(rel) + ".xdelta")
            dst.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run([xdelta, "-e", "-f", "-s", str(args.original / rel), str(src), str(dst)], check=True)
            manifest.append(f"xdelta  {rel}  gốc_sha1={sha1(args.original / rel)}")
        else:
            dst = root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            manifest.append(f"{'sửa ' if rel in changed else 'mới '}    {rel}")

    (args.out / f"{args.titleid}-manifest.txt").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    print(f"{len(changed)} file sửa, {len(added)} file mới -> {root}")
    for line in manifest:
        print("  " + line)

    if not args.no_zip:
        zpath = args.out / f"{args.titleid}-viethoa.zip"
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(root.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(args.out))
        print(f"Đã nén: {zpath}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
