# bytwx-security

Bảo mật BytwX: quét virus ClamAV theo yêu cầu, tường lửa UFW, AppArmor, hai chỉ số **Bảo mật / Phục hồi**. App GTK3, chạy `bytwx-security`.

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
2. Real-time là công tắc, chỉ quét `/home`, chỉ phát hiện không chặn file; cấu hình nằm trong khối `BEGIN/END` của `clamd.conf` — tắt là xóa sạch. Bật: **unmask trước khi enable** (OS mask service lúc boot), sau đó xác minh **CẢ `clamav-daemon` VÀ `clamav-clamonacc`** chạy thật (chờ tối đa 20s) — một service không chạy là rollback + báo thất bại. Tắt: dừng + mask lại đúng trạng thái tiết kiệm RAM.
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

## Hai chỉ số (thay cho điểm 0–100 cũ)

| Chỉ số | Tiêu chí | Ý nghĩa |
|---|---|---|
| **Bảo mật** (Security Posture) | UFW · AppArmor · DB ClamAV mới · bản vá bảo mật chờ | Mức độ bảo vệ hiện tại |
| **Phục hồi** (Recovery Readiness) | Snapshot Timeshift ≤ 14 ngày · earlyoom | Khả năng quay về khi sự cố |

- Trạng thái **N/A (chưa cài / không kiểm tra được, vd mất mạng) KHÔNG tính là đạt** —
  hiển thị "–" và bị loại khỏi mẫu số; cả nhóm N/A thì hiển thị "chưa rõ".
- Kèm nút sửa nhanh (chỉ báo lỗi thật — không có `; true` che thất bại) và nút Chấm lại chạy nền.

## Quét USB — 3 trạng thái

| Mã `clamscan` | Kết luận |
|---|---|
| 0 | Quét hoàn tất, sạch |
| 1 | Phát hiện tệp đáng ngờ |
| 2 / lỗi | **Quét KHÔNG hoàn tất** — KHÔNG BAO GIỜ báo "sạch", nhắc cập nhật DB rồi quét lại |

`--alert-exceeds-max=yes`: tệp vượt giới hạn 200 MB/800 MB được BÁO CÁO thay vì bỏ qua im lặng.

## Đóng gói

Gói `bytwx-security` ở `BytwX-Packages/packages/bytwx-security/`. Đồng bộ mã bằng `scripts/sync-from-tools.sh`. Kiểm thử runtime (GUI, EICAR, USB, audit, chấm điểm) thực hiện trên máy ảo khi build ISO.
