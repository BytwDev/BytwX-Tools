# bytwx-security

Bảo mật BytwX: quét virus ClamAV theo yêu cầu, tường lửa UFW, AppArmor, chấm điểm an toàn 0–100. App GTK3, chạy `bytwx-security`.

## Cấu trúc

```text
security/
├── bytwx-security              # App chính (GUI)
├── tools/bytwx-usb-scan        # Quét USB khi cắm (gọi từ udev/systemd)
└── data/                       # .desktop, rule udev, service
```

## Phụ thuộc

| Thành phần | Gói APT |
|---|---|
| Quét theo yêu cầu | clamav |
| Real-time (tùy chọn, tốn ~400 MB RAM) | clamav-daemon |
| Tường lửa | ufw |
| Mandatory Access | apparmor |
| Sysctl bảo mật | bytwx-hardening-setup |

## Nguyên tắc

1. Không chạy clamd thường trú khi khởi động — quét theo yêu cầu, tự quét USB khi cắm. DB virus cập nhật qua `clamav-freshclam.timer` mỗi ngày.
2. Real-time là công tắc, chỉ quét `/home`, chỉ phát hiện không chặn file; cấu hình nằm trong khối `BEGIN/END` của `clamd.conf` — tắt là xóa sạch.
3. Mọi thao tác quyền quản trị đi qua `pkexec`.
4. App không tự cài gì — phụ thuộc do gói `.deb` đảm nhiệm.
5. PUA detection tắt mặc định để giảm báo nhầm.

## Chống quét nhầm

| Cơ chế | Chi tiết |
|---|---|
| Loại trừ mặc định | `/proc`, `/sys`, `/dev`, `/run`, `/var/lib/clamav`, Docker/snap, `/media`, `/boot/efi` (regex neo đầu đường dẫn) |
| Giới hạn kích thước | `--max-filesize=200M`, `--max-scansize=800M` |
| PUA | Tắt mặc định |
| Loại trừ của người dùng | `~/.config/bytwx-security/exclude-dirs.conf` và `exclude-files.conf` (regex, mẫu trong `data/config/`) |
| clamdscan | Không hỗ trợ `--exclude-*` — loại trừ nằm trong `/etc/clamav/clamd.conf` |
| Lịch sử | `~/.local/share/bytwx-security/history.log` |

## Điểm an toàn (0–100)

5 tiêu chí × 20 điểm, đầu tab Kiểm tra: UFW bật · DB ClamAV mới (≤ 3 ngày) · snapshot Timeshift ≤ 14 ngày · earlyoom chạy · không có bản vá bảo mật chờ. Kèm nút sửa nhanh và nút Chấm lại chạy nền.

## Đóng gói

Gói `bytwx-security` ở `BytwX-Packages/packages/bytwx-security/`. Đồng bộ mã bằng `scripts/sync-from-tools.sh`. Kiểm thử runtime (GUI, EICAR, USB, audit, chấm điểm) thực hiện trên máy ảo khi build ISO.
