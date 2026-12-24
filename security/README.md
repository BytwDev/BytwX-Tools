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
| Điểm an toàn (0.6) | đầu tab **Kiểm tra** | Điểm 0–100 từ 5 tiêu chí × 20 điểm: UFW bật · DB ClamAV mới (≤3 ngày đủ điểm, ≤7 ngày nửa điểm) · có snapshot Timeshift ≤ 14 ngày (gọi `bytwx-restore --check-recent`) · earlyoom chạy · không có bản vá `-security` chờ. Nhãn màu: ≥80 An toàn tốt / 50–79 Cần chú ý / <50 Có rủi ro; kèm nút sửa nhanh (Bật UFW, Cập nhật DB, Bật earlyoom, Mở BytwX Restore, Mở BytwX Update) và nút **Chấm lại** chạy nền |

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

Gói `bytwx-security` nằm tại `BytwX-Packages/packages/bytwx-security/` (Depends và postinst xem `debian/control`, `debian/postinst`). Bản `0.6.1+bytwx2` (BytwX 0.2) thêm **Điểm an toàn hệ thống 0–100** ở tab **Kiểm tra** (5 tiêu chí + nút sửa nhanh + liên kết BytwX Restore/Update) — xem bảng trên; bản trước đã có khóa sysctl inotify/BBR, freshclam, quét USB, khắc phục nhanh. Mã nguồn ở đây được đồng bộ sang Packages bằng `scripts/sync-from-tools.sh`. Việc kiểm thử runtime (GUI, EICAR, USB, lịch quét, audit, chấm điểm) thực hiện trên máy ảo khi ISO v0.2 sẵn sàng.


