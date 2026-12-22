# BytwX Security — "Defender" của BytwX

> Trung tâm bảo mật: quét virus (ClamAV), tường lửa (ufw), AppArmor — viết bằng Python 3 + GTK3 để hoà với XFCE.

## Kiến trúc

```text
security/
├── bytwx-security              # App chính (GUI, PyGObject GTK3)
├── tools/
│   └── bytwx-usb-scan          # Script quét USB khi cắm (gọi từ udev/systemd)
└── data/
    ├── bytwx-security.desktop  # Entry menu ứng dụng
    ├── udev/99-bytwx-usb-scan.rules
    └── systemd/bytwx-usb-scan@.service
```

## Engine & phụ thuộc

| Thành phần | Gói APT | Vai trò |
|---|---|---|
| Engine quét | `clamav` | `clamscan` — quét theo yêu cầu; DB virus cập nhật qua `freshclam` |
| Real-time (tùy chọn) | `clamav-daemon` | `clamd` + `clamonacc` — ON/OFF trong app, **cảnh báo tốn ~400 MB RAM** |
| Tường lửa | `ufw` | Bật/tắt + trạng thái |
| Mandatory Access | `apparmor` | Trạng thái số profile (Ubuntu/Mint bật sẵn) |

Phụ thuộc GUI: `python3`, `python3-gi`, `gir1.2-gtk-3.0` (XFCE có sẵn).

## Nguyên tắc thiết kế (máy 2–8 GB RAM)

1. **Mặc định KHÔNG chạy clamd thường trực** — quét theo yêu cầu + tự quét USB khi cắm (udev).
2. Real-time là công tắc, bật có cảnh báo RAM rõ ràng.
3. Mọi thao tác cần quyền đi qua `pkexec` (polkit), không chạy app bằng sudo.
4. App KHÔNG tự cài gì — cài đặt phụ thuộc là việc của gói `.deb` (BytwX-Packages) khi đóng gói.

## Đóng gói về sau

`debian/control` của gói `bytwx-security` sẽ Depends: `clamav, ufw, apparmor` + postinst cài udev rule và service template. Hiện tại đây là **mã nguồn giai đoạn khung** — test thật trên máy ảo v0.1/v0.2.

## Lộ trình

- [x] Khung GUI 3 tab (Quét / Firewall / AppArmor)
- [x] Script USB auto-scan + udev + systemd template
- [ ] Quarantine có quản lý (di chuyển file, khôi phục)
- [ ] Lịch quét định kỳ (systemd timer)
- [ ] Biểu tượng tray + thống kê
