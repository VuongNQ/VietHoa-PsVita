# VietHoa-PsVita

Nơi làm bản Việt hóa cho game PS Vita. Repo chỉ chứa **công cụ, bản dịch và bản patch**, không bao giờ chứa file game gốc.

Game đang làm: **Darkest Dungeon** (xem [`games/darkest-dungeon/`](games/darkest-dungeon/README.md)).

## Cách làm chung

1. **Giải mã game** trên máy mình (Vita3K hoặc pkg2zip + psvpfstools).
2. **Xuất chữ** ra file dễ dịch, rồi dịch sang tiếng Việt.
3. **Đóng gói lại** chữ theo định dạng game đọc.
4. **Sửa font** để hiện được chữ có dấu.
5. **Tạo patch** theo cấu trúc `ux0:rePatch/<TITLEID>/`, chạy thử trên Vita thật.

Chi tiết: [`docs/quy-trinh.md`](docs/quy-trinh.md).

## Cấu trúc repo

```
docs/                     Tài liệu chung (quy trình, cài đặt Mac, font, chia sẻ patch)
games/<game>/             Mỗi game một thư mục
  README.md               TITLEID, trạng thái, ghi chú định dạng file
  translation/            Bản dịch (XML/CSV) — phần chính được commit
  font/                   Font đã sửa (ảnh + .fnt)
  notes/                  Ghi chú phân tích file
tools/                    Công cụ Python, chạy được trên Mac / Linux / Windows
tests/                    Kiểm thử cho tools/
scripts/                  Script cài đặt môi trường
.claude/                  Agent và skill cho Claude Code
work/                     (bị .gitignore) chỗ để file game đã giải mã trên máy bạn
```

## Bắt đầu nhanh

```bash
# Mac
./scripts/setup-mac.sh
# hoặc thủ công
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
```

Công cụ có sẵn:

| Lệnh | Việc |
|---|---|
| `python tools/make_patch.py work/<TITLEID>/original work/<TITLEID>/modified --titleid <TITLEID>` | So sánh bản gốc và bản đã sửa, chép file thay đổi vào `dist/rePatch/<TITLEID>/` và nén zip |
| `python tools/check_font.py <font.fnt> --text <file dịch...>` | Liệt kê ký tự tiếng Việt mà font còn thiếu |
| `python tools/inspect_bin.py <file>` | Soi nhanh file nhị phân lạ (header, chuỗi, bảng offset) để tìm định dạng |

## Nguyên tắc

- **Không commit file game** (`.pkg`, zRIF, eboot, ảnh/âm thanh gốc, file `.loc` gốc). `.gitignore` đã chặn sẵn thư mục `work/` và các đuôi file đó.
- Chỉ phát hành **file đã sửa** hoặc **xdelta**.
- Muốn dùng lại bản dịch của nhóm khác thì phải xin phép và ghi công.
