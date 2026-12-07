import struct
import sys
import zipfile
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import check_font  # noqa: E402
import inspect_bin  # noqa: E402
import make_patch  # noqa: E402
from vietnamese import VIETNAMESE_EXTRA, VIETNAMESE_FULL  # noqa: E402


def _text_fnt(chars: str) -> bytes:
    lines = ['info face="Test" size=16', f"chars count={len(chars)}"]
    lines += [f"char id={ord(c)} x=0 y=0 width=8 height=8 xoffset=0 yoffset=0 xadvance=8 page=0 chnl=15"
              for c in chars]
    return "\n".join(lines).encode()


def _binary_fnt(chars: str) -> bytes:
    body = b"".join(struct.pack("<IHHHHhhhBB", ord(c), 0, 0, 8, 8, 0, 0, 8, 0, 15) for c in chars)
    return b"BMF\x03" + bytes([4]) + struct.pack("<I", len(body)) + body


def test_vietnamese_set():
    assert len(VIETNAMESE_EXTRA) == 134
    assert "ệ" in VIETNAMESE_EXTRA and "Đ" in VIETNAMESE_EXTRA


def test_parse_text_xml_binary():
    chars = "Aaăệ"
    want = {ord(c) for c in chars}
    assert check_font.parse_fnt(_text_fnt(chars)) == want
    xml = "<font><chars>" + "".join(f'<char id="{ord(c)}"/>' for c in chars) + "</chars></font>"
    assert check_font.parse_fnt(xml.encode()) == want
    assert check_font.parse_fnt(_binary_fnt(chars)) == want


def test_check_font_reports_missing(tmp_path, capsys):
    fnt = tmp_path / "f.fnt"
    fnt.write_bytes(_text_fnt(VIETNAMESE_FULL.replace("ệ", "")))
    assert check_font.main([str(fnt)]) == 1
    assert "ệ" in capsys.readouterr().out

    fnt.write_bytes(_text_fnt(VIETNAMESE_FULL))
    assert check_font.main([str(fnt)]) == 0


def test_check_font_with_text(tmp_path):
    fnt = tmp_path / "f.fnt"
    fnt.write_bytes(_text_fnt("Xin chào"))
    txt = tmp_path / "t.txt"
    txt.write_text("Xin chào", encoding="utf-8")
    assert check_font.main([str(fnt), "--text", str(txt)]) == 0


def test_make_patch(tmp_path):
    orig, mod, out = tmp_path / "o", tmp_path / "m", tmp_path / "dist"
    for d in (orig, mod):
        (d / "localization").mkdir(parents=True)
        (d / "sce_sys").mkdir()
        (d / "same.bin").write_bytes(b"same")
        (d / "sce_sys" / "param.sfo").write_bytes(b"x")
    (orig / "localization" / "english.loc").write_bytes(b"hello")
    (mod / "localization" / "english.loc").write_bytes(b"xin chao")
    (mod / "fonts").mkdir()
    (mod / "fonts" / "new.fnt").write_bytes(b"font")
    (mod / "sce_sys" / "param.sfo").write_bytes(b"changed but skipped")

    rc = make_patch.main([str(orig), str(mod), "--titleid", "PCSE00919", "--out", str(out)])
    assert rc == 0
    root = out / "rePatch" / "PCSE00919"
    assert (root / "localization" / "english.loc").read_bytes() == b"xin chao"
    assert (root / "fonts" / "new.fnt").exists()
    assert not (root / "same.bin").exists()
    assert not (root / "sce_sys").exists()
    names = zipfile.ZipFile(out / "PCSE00919-viethoa.zip").namelist()
    assert "rePatch/PCSE00919/localization/english.loc" in names


def test_inspect_bin_runs(tmp_path, capsys):
    payload = struct.pack("<II", 2, 16) + "Hello world".encode() + "Xin chào bạn".encode()
    f = tmp_path / "x.bin"
    f.write_bytes(b"LOC1" + zlib.compress(payload))
    assert inspect_bin.main([str(f)]) == 0
    out = capsys.readouterr().out
    assert "zlib" in out and "Xin chào bạn" in out
