# bytwx-update

Cập nhật hợp nhất cho BytwX: gói BytwX (từ Release + xác minh SHA-256), APT, Flatpak, firmware và dữ liệu bảo vệ ClamAV. Kèm timer kiểm tra hằng ngày — chỉ nhắc, không tự cài, không bao giờ tự khởi động lại máy.

## Cách chạy

```bash
bytwx-update                 # mở giao diện
bytwx-update --check         # chỉ kiểm tra, in tóm tắt
bytwx-update --check --notify  # kiểm tra + thông báo desktop nếu có bản mới
```

Timer user (bật sẵn): `systemctl --user list-timers 'bytwx-*'`.

## 4 nhóm cập nhật

| Nhóm | Làm gì |
|---|---|
| Gói BytwX | Tải `.deb` từ Release `BytwDev/BytwX-Packages`, kiểm tra SHA-256 rồi cài qua pkexec, xong `apt-mark hold` lại |
| APT | `apt-get update` + `apt-get -y upgrade` |
| Flatpak | `flatpak update -y --noninteractive` (nếu có Flatpak) |
| Firmware & ClamAV | `freshclam` + `fwupd get-updates` |

## An toàn

- `.deb` phải khớp **cả** `SHA256SUMS` **lẫn** `update-manifest.json` (`packages[].sha256`) — lệch là từ chối cài; xác minh chạy lại bên trong phiên pkexec ngay trước khi cài.
- Release có `SHA256SUMS.sig` (ký minisign) thì bắt buộc xác minh chữ ký bằng public key
  tại `/etc/bytwx/bytwx-minisign.pub` — thiếu key hoặc thiếu minisign là từ chối cài.
- Bản vá đánh mã `BX01.YYYYMMDD.NN`, so từng gói với bản đang cài; **không cài khi
  phiên bản remote cũ hơn hoặc không so sánh được** (chống downgrade).
- Tạm ẩn nhắc cập nhật dùng định dạng chuẩn **epoch (giây)** — both bytwx-update và
  Cài đặt ghi/đọc chung một định dạng, có test đọc chéo trong `tests/`.
- Sau khi cài, bản vá ghi vào `~/.config/bytwx-update/history.json` (hiện trong Cài đặt › BytwX Update › Lịch sử cập nhật).
- Tạm ẩn nhắc 7 ngày: `~/.config/bytwx-update/paused-until`.

## Trạng thái lưu trên máy

| Đường dẫn | Nội dung |
|---|---|
| `~/.config/bytwx-update/paused-until` | Thời điểm hết tạm ẩn nhắc |
| `~/.config/bytwx-update/history.json` | Lịch sử bản vá đã cài |
| `/var/lib/bytwx-update/bytwx-packages.tag` | Tag Release đã cài gần nhất |

## Kiểm tra

1. `bytwx-update --check` trên máy ảo — không đổi gì trên hệ thống.
2. Cập nhật nhóm BytwX xong → `apt-mark showhold` vẫn còn hold.
3. `journalctl --user -u bytwx-update-check.service -n 30` — xem log timer.
