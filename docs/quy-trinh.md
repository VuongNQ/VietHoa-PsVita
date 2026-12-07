# Quy trình Việt hóa một game PS Vita

Áp dụng cho mọi game. Phần riêng của từng game nằm trong `games/<game>/README.md`.

## 0. Chuẩn bị

- Vita đã có HENkaku/Ensō, VitaShell, plugin **rePatch** (thêm `*ALL` + `ux0:tai/repatch.skprx` hoặc theo hướng dẫn của bản rePatch bạn dùng).
- File `.pkg` và chuỗi **zRIF** của game **bạn sở hữu**.
- Máy tính: xem [`cai-dat-mac.md`](cai-dat-mac.md) nếu dùng Mac.

## 1. Giải mã

Cách dễ nhất: cài game vào **Vita3K** (File → Install .pkg, dán zRIF). File đã giải mã nằm ở:

- macOS: `~/Library/Application Support/Vita3K/Vita3K/ux0/app/<TITLEID>/`
- Windows: `%APPDATA%\Vita3K\Vita3K\ux0\app\<TITLEID>\`
- Hoặc chuột phải vào game trong Vita3K → *Open Folder*.

Chép **toàn bộ** thư mục đó vào repo tại `work/<TITLEID>/original/` (thư mục `work/` bị git bỏ qua), rồi tạo bản sao làm việc:

```bash
cp -R work/<TITLEID>/original work/<TITLEID>/modified
```

Bản cập nhật (patch của game) cài vào Vita3K sẽ nằm ở `ux0/patch/<TITLEID>/`; nếu có thì lấy bản đó làm gốc vì rePatch nạp đè lên bản mới nhất.

## 2. Tìm chữ và font

```bash
ls -R work/<TITLEID>/original > games/<game>/notes/file-list.txt
python tools/inspect_bin.py work/<TITLEID>/original/<đường dẫn file chữ>
```

Ghi lại kết quả vào `games/<game>/notes/`.

## 3. Dịch

- Xuất chữ ra XML/CSV, dịch, lưu vào `games/<game>/translation/` (được commit).
- Dùng `glossary.csv` để thống nhất thuật ngữ.

## 4. Đóng gói chữ

Dùng công cụ riêng của game (xem README game) để ghi bản dịch vào `work/<TITLEID>/modified/...`.

## 5. Font

Xem [`font.md`](font.md). Kiểm tra ký tự thiếu:

```bash
python tools/check_font.py work/<TITLEID>/modified/<font>.fnt --text games/<game>/translation/*.xml
```

## 6. Tạo patch và chạy thử

```bash
python tools/make_patch.py work/<TITLEID>/original work/<TITLEID>/modified --titleid <TITLEID>
```

Kết quả: `dist/rePatch/<TITLEID>/...` và `dist/<TITLEID>-viethoa.zip`. Chép thư mục `rePatch` vào gốc `ux0:` của Vita (qua VitaShell FTP/USB), khởi động lại game.

Chạy thử sơ bộ trên Vita3K được thì tốt, nhưng **kết quả cuối phải xem trên máy thật**.

## 7. Phát hành

Xem [`chia-se-patch.md`](chia-se-patch.md).
