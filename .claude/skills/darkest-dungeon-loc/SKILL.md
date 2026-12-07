---
name: darkest-dungeon-loc
description: Kiến thức riêng về file chữ và font của Darkest Dungeon (PC và PS Vita). Dùng khi làm việc với localization/*.loc, *.loc2, *.string_table.xml hoặc font của Darkest Dungeon.
---

# Darkest Dungeon: chữ và font

Đọc `games/darkest-dungeon/README.md` trước: đó là nguồn cập nhật nhất. Phần dưới là kiến thức nền.

## Bản PC

- Chữ nguồn: `localization/*.string_table.xml`. Cấu trúc:
  ```xml
  <root>
    <language id="english">
      <entry id="str_xxx"><![CDATA[Văn bản]]></entry>
    </language>
  </root>
  ```
- `<language id="english">` phải có (kể cả rỗng), nếu không công cụ biên dịch báo lỗi.
- Biên dịch ra `<ngôn ngữ>.loc2` (bản mới) hoặc `.loc` (bản cũ) bằng `localization.exe` hoặc `steam_workshop_upload.exe` với `project.xml` đặt `<UploadMode>dont_submit</UploadMode>`. Cả hai chỉ có cho Windows.
- Game chỉ đọc `.loc`/`.loc2`, không đọc XML.
- Thẻ trong chuỗi: `{colour_start|<tên màu>}...{colour_end}`, ZWSP (U+200B). Một số chuỗi (ví dụ `buff_stat_tooltip_upgrade_discount*`) giới hạn ~127 ký tự kể cả thẻ.
- Mẹo: đặt bản dịch vào ngôn ngữ `english` để khỏi phải thêm ngôn ngữ mới vào menu.

## Bản PS Vita

- TITLEID: PCSE00919 (US), PCSB01017 (EU), PCSG01154 (Asia).
- Định dạng `.loc` trên Vita: **chưa xác minh**. Save được gói thành `profile_N.z` (container nén zlib), nên dữ liệu game có thể cũng bị đóng gói khác PC.
- Khi có file mẫu: dùng agent `phan-tich-dinh-dang`, mục tiêu là `tools/dd_loc.py` có `export`/`import`, round-trip byte-for-byte, để khỏi phụ thuộc công cụ Windows.

## Font

- Nhiều khả năng là bitmap font + file mô tả. Kiểm tra bằng `tools/check_font.py`. Hướng sửa: `docs/font.md`.
