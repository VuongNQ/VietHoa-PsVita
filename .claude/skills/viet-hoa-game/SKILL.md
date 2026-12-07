---
name: viet-hoa-game
description: Quy trình Việt hóa một game PS Vita trong repo này, từ giải mã, xuất chữ, dịch, sửa font đến tạo patch rePatch. Dùng khi bắt đầu game mới hoặc khi người dùng hỏi bước tiếp theo.
---

# Việt hóa game PS Vita

Làm theo thứ tự. Mỗi bước xong thì cập nhật checklist trong `games/<game>/README.md`.

## 1. Thiết lập game mới

- Tạo `games/<game>/` với `README.md` (TITLEID theo vùng, phiên bản, trạng thái), `translation/glossary.csv`, `notes/`, `font/`. Lấy `games/darkest-dungeon/` làm mẫu.
- TITLEID tra ở danh sách tương thích Vita3K (github.com/Vita3K/compatibility, tiêu đề issue có dạng `Tên game [PCSE00000]`).

## 2. Giải mã (người dùng làm trên máy họ)

Hướng dẫn họ theo `docs/quy-trinh.md` mục 1: cài `.pkg` + zRIF vào Vita3K, chép `ux0/app/<TITLEID>/` vào `work/<TITLEID>/original/`, tạo bản sao `modified/`. Nếu có bản cập nhật thì lấy `ux0/patch/<TITLEID>/`.

Không bao giờ yêu cầu họ gửi nguyên game hay zRIF lên repo.

## 3. Tìm chữ và font

- `ls -R` thư mục game → `games/<game>/notes/file-list.txt`.
- Tìm thư mục có tên như `localization`, `text`, `lang`, `font(s)`, file `.loc`, `.txt`, `.xml`, `.json`, `.fnt`, `.gxt`, `.psarc`.
- Định dạng lạ: giao cho agent `phan-tich-dinh-dang`.

## 4. Dịch

- Giao cho agent `dich-thuat`, theo từng file hoặc nhóm chuỗi (ưu tiên menu/UI trước).
- Bản dịch lưu ở `games/<game>/translation/` và được commit.

## 5. Font

- `python tools/check_font.py <font.fnt> --text games/<game>/translation/*` để biết thiếu gì.
- Cách sửa: `docs/font.md`.

## 6. Đóng gói và tạo patch

- Ghi bản dịch vào `work/<TITLEID>/modified/` bằng công cụ của game.
- `python tools/make_patch.py work/<TITLEID>/original work/<TITLEID>/modified --titleid <TITLEID>`
- Người dùng chép `dist/rePatch/` vào `ux0:` và chạy trên máy thật.

## 7. Kiểm tra trước khi commit

- `git status`: không có gì trong `work/`, `dist/`, không có `.pkg`, `.loc` gốc.
- `python -m pytest`.
