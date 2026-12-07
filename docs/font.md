# Font tiếng Việt cho game dùng bitmap font

Phần lớn game Vita vẽ chữ từ **ảnh font** (bitmap) kèm một file mô tả vị trí từng ký tự. Định dạng phổ biến nhất là **BMFont** (`.fnt` dạng text, XML hoặc nhị phân) + ảnh `.png`/`.dds`/`.gxt`.

## Bộ ký tự tiếng Việt cần có

134 ký tự có dấu (67 thường + 67 hoa) ngoài bảng ASCII:

```
àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ
ÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴĐ
```

`tools/check_font.py` dùng đúng danh sách này.

## Ba cách xử lý

1. **Tạo lại font** bằng Hiero/BMFont từ một font TTF có hỗ trợ tiếng Việt, giữ nguyên tên file, kích thước ảnh và `lineHeight`/`base` gần với bản gốc. Nhanh nhất nếu game đọc `.fnt` chuẩn.
2. **Vẽ thêm ký tự** vào ảnh gốc (chỗ trống), rồi thêm dòng `char id=...` vào `.fnt`. Giữ được phong cách font gốc.
3. **Thay ký tự ít dùng** (ví dụ ký tự tiếng Đức/Pháp) bằng ký tự Việt nếu game giới hạn số ký tự hoặc dùng bảng mã riêng. Khi đó công cụ đóng gói chữ phải đổi mã tương ứng.

## Lưu ý

- Ảnh trên Vita có thể ở dạng `.gxt` (định dạng texture của Vita). Cần chuyển sang PNG để sửa rồi chuyển ngược lại (ví dụ dùng Scarlet hoặc công cụ GXT).
- Chữ có dấu chồng (ế, ặ) cao hơn chữ thường: kiểm tra dấu không bị cắt ở dòng trên.
- Luôn kiểm tra trên máy thật.
