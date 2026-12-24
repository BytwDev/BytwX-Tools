# BytwX-Tools

Mã nguồn các công cụ của BytwX. Chỉ chứa mã nguồn — đóng gói `.deb` và CI build nằm ở `BytwX-Packages`.

## Cấu trúc

```text
BytwX-Tools/
├── bytwx-center/     # Cài đặt BytwX — 12 mục kiểu Windows 11, trang con có breadcrumb
├── bytwx-update/     # Cập nhật hợp nhất: gói BytwX + APT + Flatpak, mã bản vá BX01.YYYYMMDD.NN
├── bytwx-extras/     # Tiện ích hằng ngày: chia cửa sổ, bảng tiện ích, OCR, clipboard, trợ lý .exe…
├── bytwx-clean/      # Dọn rác một chạm
├── bytwx-doctor/     # Chẩn đoán và sửa lỗi thường gặp
├── bytwx-firstboot/  # Trợ lý thiết lập sau khi cài
├── bytwx-info/       # Thông tin hệ thống trong terminal
├── bytwx-restore/    # Mốc khôi phục hệ thống (Timeshift)
├── bytwx-startup/    # Ứng dụng tự chạy khi đăng nhập
├── bytwx-profile/    # Sao lưu thiết lập cá nhân
├── bytwx-uninstaller/# Gỡ ứng dụng
├── security/         # Bảo mật: quét ClamAV, tường lửa, AppArmor
└── mintwelcome/      # Màn hình chào mừng (thay bản Mint)
```

## Cách làm việc

1. Sửa mã nguồn ở đây.
2. Chạy `bash scripts/sync-from-tools.sh ../BytwX-Tools` trong `BytwX-Packages` để đồng bộ (CI kiểm tra, lệch là build đỏ).
3. Tăng version trong `packages/<tên-gói>/debian/changelog`, commit và đẩy tag.

## Ghi chú

- Bản gốc của các công cụ Mint clone vào `vendor/` (gitignored) chỉ để đối chiếu.
- Giao diện desktop (theme, panel, con trỏ, hình nền) nằm ở `BytwX-Desktop`.
- Gói nào không cần sửa code thì cài thẳng từ kho APT, không đưa vào đây.
