# Hướng dẫn cho Claude trong repo này

Repo Việt hóa game PS Vita. Người dùng viết tiếng Việt: **trả lời bằng tiếng Việt**.

## Quy tắc cứng

- **Không bao giờ commit hay đẩy lên file game gốc**: `.pkg`, zRIF, `eboot.bin`, `sce_sys/`, file `.loc`/`.loc2` gốc, ảnh, âm thanh, video. Chỉ commit bản dịch (XML/CSV/JSON văn bản), font đã sửa, công cụ, tài liệu.
- File game đã giải mã nằm trong `work/` (bị `.gitignore`). Trước mỗi commit chạy `git status` và kiểm tra không có gì từ `work/`, `dist/`.
- Không hướng dẫn tải game lậu, không đưa link tải game.
- Bản dịch của nhóm khác: chỉ dùng khi người dùng xác nhận đã xin phép; ghi công trong README của game.

## Cấu trúc

- `tools/` — Python 3.10+, chỉ dùng thư viện chuẩn (trừ khi ghi trong `requirements.txt`). Mỗi công cụ là một CLI có `--help`, chạy được trên macOS.
- `tests/` — pytest. Chạy `python -m pytest`.
- `games/<game>/README.md` — TITLEID, định dạng file đã biết, trạng thái. Cập nhật khi phát hiện điều mới.
- `docs/` — tài liệu chung.

## Khi phân tích định dạng file lạ

1. Chạy `python tools/inspect_bin.py <file>` để xem header, chuỗi, khả năng là bảng offset.
2. So sánh với file tương ứng của bản PC nếu có.
3. Ghi kết quả vào `games/<game>/notes/` trước khi viết công cụ.
4. Viết công cụ đọc → ghi lại → so sánh byte với bản gốc (round-trip) trước khi sửa nội dung.

## Khi dịch

- Dùng bảng thuật ngữ `games/<game>/translation/glossary.csv`; thêm thuật ngữ mới vào đó.
- Giữ nguyên thẻ định dạng (`{colour_start|...}`, `%s`, `\n`, ký tự ZWSP).
- Chú ý độ dài: chữ tiếng Việt thường dài hơn tiếng Anh; ghi chú các chuỗi có giới hạn.

## Lệnh hay dùng

```bash
python -m pytest
python tools/make_patch.py <original> <modified> --titleid <TITLEID>
python tools/check_font.py <font.fnt> --text <files...>
python tools/inspect_bin.py <file>
```
