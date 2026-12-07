# Chia sẻ bản patch

## Được phép phát hành

- File đã sửa chứa **bản dịch và font của mình** (thư mục `rePatch/<TITLEID>/`).
- File **xdelta** (chỉ chứa phần khác biệt) khi file đã sửa vẫn chứa nhiều dữ liệu gốc.

## Không phát hành

- Nguyên game, `.pkg`, `.vpk`, zRIF, hoặc link tải game.
- Bản dịch của nhóm khác khi chưa được phép.

## Tạo gói

```bash
python tools/make_patch.py work/<TITLEID>/original work/<TITLEID>/modified --titleid <TITLEID>
# Thêm --xdelta để tạo file .xdelta thay vì chép nguyên file (cần cài xdelta3)
```

Trong gói nên có `README.txt`: tên game, TITLEID và phiên bản game đã thử, cách cài (chép `rePatch` vào `ux0:`), người dịch và ghi công.
