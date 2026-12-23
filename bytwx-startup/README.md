# BytwX Startup 1.0 — Quản lý khởi động thông minh

Liệt kê **mọi thứ tự chạy khi đăng nhập** kèm nhãn mức độ và RAM, bật/tắt ngay:

| Loại | Nguồn | Cách tắt |
|---|---|---|
| Ứng dụng | `~/.config/autostart/*.desktop` + `/etc/xdg/autostart/*.desktop` | Ghi `Hidden=true` vào file user (file hệ thống không sửa) |
| Dịch vụ người dùng | `systemctl --user list-unit-files --state=enabled` | `systemctl --user disable --now` |
| Dịch vụ hệ thống | `systemctl list-unit-files --state=enabled` | `pkexec systemctl disable --now` (hộp thoại xác nhận) |

- **Mức độ tự động**: Nhẹ (applet nhỏ: nm-applet, clipman, fcitx5…), Trung bình
  (bluetooth, cups, update-notifier, Telegram…), Nặng (steam, chrome/firefox,
  VirtualBox, docker, mysql, Zoom…). Đánh dấu màu: xanh / vàng / đỏ.
- **RAM**: đọc RSS thật từ `/proc/<pid>/status` khi app đang chạy (hiện số thường),
  ước lượng theo mức khi chưa chạy (hiện dấu `~`). Tổng RAM khởi động hiển thị đầu cửa sổ.
- Dịch vụ lõi (systemd-*, dbus, NetworkManager, lightdm, polkit, pipewire, ufw…)
  bị **khóa** với chú thích "không nên tắt".
- Lọc nhanh: Tất cả / Nhẹ / Trung bình / Nặng / theo loại.

## CLI

```bash
bytwx-startup --list    # in danh sách dạng text + tổng RAM ước tính
```

## Test

1. `bytwx-startup --list` — xem tổng RAM ước tính.
2. GUI: tắt 1 app nhẹ (vd Flameshot nếu có autostart) → file `~/.config/autostart/<app>.desktop` có `Hidden=true`; bật lại → biến mất.
3. Đăng xuất/đăng nhập: app đã tắt không còn tự chạy.
