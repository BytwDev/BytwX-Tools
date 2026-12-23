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
| Tường lửa | `ufw` | Bật/tắt + trạng thái + chính sách mặc định |
| Mandatory Access | `apparmor` | Trạng thái số profile (Ubuntu/Mint bật sẵn) |
| Tinh chỉnh sysctl | `bytwx-hardening-setup` | Ghi `/etc/sysctl.d/99-bytwx-security.conf` (ẩn kernel, chống SYN flood/giả mạo nguồn, chặn redirect ICMP, ASLR, bảo vệ hardlink/symlink, Yama ptrace, hạn mức inotify cho IDE, BBR+fq cho mạng yếu) |
| Chẩn đoán | tab **Kiểm tra** / `bytwx-security --audit` | UFW, AppArmor, mức khớp sysctl, tuổi DB ClamAV, lịch quét, real-time, SSH, cổng nghe công khai + nút **Khắc phục nhanh** (bật UFW + sysctl trong 1 lần pkexec) |

Phụ thuộc GUI: `python3`, `python3-gi`, `gir1.2-gtk-3.0` (XFCE có sẵn).

## Nguyên tắc thiết kế (máy 2–8 GB RAM)

1. **Mặc định KHÔNG chạy clamd thường trực** — quét theo yêu cầu + tự quét USB khi cắm (udev).
2. Real-time là công tắc: chỉ quét **/home**, chỉ **PHÁT HIỆN không chặn file** (`OnAccessPrevention false`), bật có cảnh báo RAM. Cấu hình nằm trong khối đánh dấu BEGIN/END trong `clamd.conf` — tắt là xóa sạch, không để rác.
3. Mọi thao tác cần quyền đi qua `pkexec` (polkit), không chạy app bằng sudo.
4. App KHÔNG tự cài gì — cài đặt phụ thuộc là việc của gói `.deb` (BytwX-Packages) khi đóng gói.
5. Không bật PUA detection (heuristic báo nhầm nhiều nhất của ClamAV) — giảm false positive từ gốc.

## Chống quét nhầm (false positive / quét sai chỗ)

| Cơ chế | Chi tiết |
|---|---|
| Loại trừ mặc định khi quét toàn bộ | `/proc`, `/sys`, `/dev`, `/run` (pseudo-fs — quét sẽ treo máy), `/var/lib/clamav` (DB — heuristic dễ báo nhầm), Docker/snap, `/media`, `/boot/efi`. Regex được neo `^/proc(/|$)` để không trúng nhầm `/usr/share/proc...` |
| Giới hạn kích thước | `--max-filesize=200M`, `--max-scansize=800M` — bỏ qua ISO/phim/ổ ảo khổng lồ thay vì "Skipped" âm thầm |
| PUA | Mặc định **tắt** (clamscan không nhận cờ `--detect-pua`) |
| Config người dùng | `~/.config/bytwx-security/exclude-dirs.conf` + `exclude-files.conf` (regex, mẫu trong `data/config/`) |
| clamdscan | KHÔNG hỗ trợ `--exclude-*` — loại trừ của clamd nằm trong `/etc/clamav/clamd.conf` (app ghi chú rõ khi chạy chế độ này) |
| Lịch sử | Mỗi lần quét ghi 1 dòng vào `~/.local/share/bytwx-security/history.log` |

## Đóng gói

Gói `bytwx-security` nằm tại `BytwX-Packages/packages/bytwx-security/` (Depends và postinst xem `debian/control`, `debian/postinst`). Bản `0.5+bytwx1` (BytwX 0.2) thêm khóa sysctl `fs.inotify.max_user_watches/max_user_instances` (IDE/watcher) và `net.core.default_qdisc=fq` + `net.ipv4.tcp_congestion_control=bbr` (mạng 4G/WiFi yếu); cùng các nâng cấp trước đó: cập nhật DB virus bằng freshclam, quét nhanh Downloads/USB, tinh chỉnh sysctl mở rộng và tab **Kiểm tra** chẩn đoán bảo mật; mã nguồn ở đây được đồng bộ sang Packages bằng `scripts/sync-from-tools.sh`. Việc kiểm thử runtime (GUI, EICAR, USB, lịch quét, audit) thực hiện trên máy ảo khi ISO v0.2 sẵn sàng.

## Lộ trình

- [x] Khung GUI 3 tab (Quét / Firewall / AppArmor)
- [x] Script USB auto-scan + udev + systemd template
- [x] Quarantine có quản lý (metadata json, khôi phục, xóa vĩnh viễn)
- [x] Lịch quét định kỳ (bytwx-quickscan.timer — CN 03:00, chỉ phát hiện + thông báo)
- [x] Đóng gói .deb: BytwX-Packages/packages/bytwx-security/ (postinst nạp udev+systemd)
- [x] Selftest EICAR tự động: `bytwx-security-selftest`
- [x] Checklist kiểm thử máy ảo: tests/test-checklist.md
- [x] BytwX 0.2: cập nhật DB virus (freshclam), quét nhanh Downloads/USB, tinh chỉnh sysctl mở rộng
- [x] BytwX 0.2: tab Kiểm tra chẩn đoán bảo mật + `bytwx-security --audit` + Khắc phục nhanh
- [x] BytwX 0.2: mở rộng sysctl — inotify cho IDE/watcher, BBR + fq cho mạng yếu
- [ ] Biểu tượng tray + thống kê
- [ ] Quarantine file hệ thống (quyền root, qua pkexec)

## Kiểm thử

1. Trên máy ảo: chạy `bytwx-security-selftest` — tự kiểm engine + phát hiện EICAR + cách ly + khôi phục.
2. Làm theo `tests/test-checklist.md` (USB, lịch, chống quét nhầm, real-time, quyền).
