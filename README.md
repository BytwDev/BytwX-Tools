# BytwX-Tools

Mã nguồn các công cụ của BytwX. Chỉ chứa mã nguồn — đóng gói `.deb` và CI build nằm ở `BytwX-Packages`.

## Cấu trúc

```text
BytwX-Tools/
├── bytwx-center/     # Cài đặt BytwX — 12 mục kiểu Win 11 (sidebar icon màu Win11/Fluent)
├── bytwx-update/     # Cập nhật hợp nhất + timeout thật cho script root (kill cả nhóm)
├── bytwx-extras/     # Tiện ích hằng ngày: snap, widgets, OCR, clipboard, trợ lý .exe…
├── bytwx-clean/      # Dọn rác một chạm
├── bytwx-doctor/     # Chẩn đoán — chỉ sửa quyền home ở mục XÁC ĐỊNH (không chown -R)
├── bytwx-firstboot/  # Thiết lập lần đầu: kết quả TỪNG tác vụ (BYTWX-TASK marker), lỗi ⇒ không done
├── bytwx-info/       # Thông tin hệ thống trong terminal
├── bytwx-restore/    # Timeshift: gọi qua argv (chặn shell injection), bảo toàn exit code
├── bytwx-startup/    # Ứng dụng tự chạy khi đăng nhập
├── bytwx-profile/    # Backup/restore: chặn symlink cha, chống tar-bomb, xác minh SHA256 manifest
├── bytwx-uninstaller/# Gỡ ứng dụng — báo kết quả từng bước (purge/autoremove/data/flatpak)
├── security/         # Bảo mật: 2 chỉ số Bảo mật/Phục hồi, USB scan 3 trạng thái, Real-time verify
├── tests/            # pytest các hàm thuần (CI chạy)
└── mintwelcome/      # Màn hình chào mừng (thay bản Mint)
```

## Nguyên tắc an toàn (sau audit)

- Dữ liệu người dùng KHÔNG BAO GIỜ nội suy vào chuỗi shell chạy qua `pkexec` — dùng argv trực tiếp
  (Restore, Update tạo snapshot, Profile sinh helper Python tự kiểm tra lại định dạng).
- Mã thoát phải phản ánh đúng thực tế: không có `; true` che lỗi, thao tác lỗi KHÔNG báo thành công.
- Trạng thái N/A (chưa cài / không kiểm tra được) không được tính là đạt trong chấm điểm.
- Timeout thật cho tiến trình dài: reader thread + `killpg` cả nhóm tiến trình.

## Cách làm việc

1. Sửa mã nguồn ở đây.
2. Chạy `bash scripts/sync-from-tools.sh ../BytwX-Tools` trong `BytwX-Packages` để đồng bộ (CI kiểm tra, lệch là build đỏ).
3. Tăng version trong `packages/<tên-gói>/debian/changelog`, commit và đẩy tag.

## Ghi chú

- Bản gốc của các công cụ Mint clone vào `vendor/` (gitignored) chỉ để đối chiếu.
- Giao diện desktop (theme, panel, con trỏ, hình nền) nằm ở `BytwX-Desktop`.
- Gói nào không cần sửa code thì cài thẳng từ kho APT, không đưa vào đây.
