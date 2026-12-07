# Cài đặt môi trường trên Mac

## Tự động

```bash
./scripts/setup-mac.sh
```

Script sẽ: kiểm tra Homebrew, cài Python 3 và `xdelta`, tạo `.venv`, cài `requirements.txt`, chạy test. Không tự cài Vita3K hay phần mềm trả phí.

## Thủ công

| Việc | Công cụ | Ghi chú |
|---|---|---|
| Giải mã `.pkg` | [Vita3K](https://vita3k.org) bản macOS | Chạy được cả Intel lẫn Apple Silicon. Dán zRIF khi cài. |
| Python | `brew install python` | Cần 3.10+ |
| Tạo xdelta | `brew install xdelta` | Chỉ cần khi phát hành dạng xdelta |
| Sửa XML | VS Code | Bật hiển thị ký tự ẩn để không xóa nhầm ZWSP |
| Sửa ảnh font | GIMP / Photoshop | |
| Tạo bitmap font | [Hiero](https://libgdx.com/wiki/tools/hiero) (Java) hoặc Glyph Designer | Xuất `.fnt` dạng BMFont |
| Chép file sang Vita | VitaShell (FTP: nhấn SELECT) + Finder/Cyberduck | |

## Công cụ chỉ có cho Windows

Một số game có công cụ biên dịch chỉ chạy trên Windows (ví dụ `localization.exe` của Darkest Dungeon bản PC). Thứ tự ưu tiên:

1. **Viết công cụ Python thay thế** trong `tools/` (mục tiêu của repo này).
2. CrossOver (trả phí) hoặc Wine.
3. Máy ảo Windows (Parallels / UTM).
