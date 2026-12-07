# Darkest Dungeon (PS Vita)

**Trạng thái:** chưa giải mã. Chờ danh sách file và mẫu file `localization/`, `fonts/` của bản Vita.

## TITLEID

Lấy từ danh sách tương thích Vita3K:

| Vùng | TITLEID | Thư mục rePatch |
|---|---|---|
| Mỹ | PCSE00919 | `ux0:rePatch/PCSE00919/` |
| Châu Âu | PCSB01017 | `ux0:rePatch/PCSB01017/` |
| Châu Á | PCSG01154 | `ux0:rePatch/PCSG01154/` |

Ghi lại bản bạn đang dùng và phiên bản game (xem `sce_sys/param.sfo` hoặc trong Vita3K): **chưa biết**.

## Đã biết

- **Bản PC**: chữ nguồn ở `localization/*.string_table.xml`, biên dịch ra `.loc2` (bản mới) hoặc `.loc` (bản cũ) bằng `localization.exe` hoặc `steam_workshop_upload.exe` (chỉ có cho Windows).
- **Bản Vita**: chưa xác minh định dạng. Save được gói thành `profile_N.z` (container nén zlib, xem [nikarh/darkest-vita-savefile-parser](https://github.com/nikarh/darkest-vita-savefile-parser)), nên dữ liệu game có thể được đóng gói khác PC.
- **Vita3K**: Vulkan lỗi màn hình trắng/đen, OpenGL lúc được lúc không ([issue #1334](https://github.com/Vita3K/compatibility/issues/1334)). Dùng Vita3K để cài và giải mã; chạy thử trên máy thật.
- **Bản Việt hóa PC**: topic "[PC] Darkest Dungeon – Hầm ngục Điên loạn" trên gametiengviet.com (đánh dấu hoàn thành). **Chưa xin phép** dùng lại.

## Thẻ định dạng trong chuỗi (bản PC)

Giữ nguyên khi dịch:

- `{colour_start|bleed}...{colour_end}` — tô màu
- Ký tự ZWSP (U+200B) — không được xóa
- `%s`, `%d`, `\n`

## Việc tiếp theo

- [ ] Giải mã, lưu `notes/file-list.txt`
- [ ] Soi file `localization/` bằng `tools/inspect_bin.py`, ghi vào `notes/loc-format.md`
- [ ] Viết `tools/dd_loc.py`: xuất `.loc` → XML và đóng gói XML → `.loc` (round-trip byte-for-byte trước)
- [ ] Kiểm tra font bằng `tools/check_font.py`
- [ ] Dịch (bắt đầu từ menu, UI, tên anh hùng)
- [ ] Tạo patch, chạy trên máy thật

## Ghi công

(Điền khi có người dịch / nguồn bản dịch được phép dùng.)
