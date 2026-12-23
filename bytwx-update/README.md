# BytwX Update 1.1 — trung tâm cập nhật hợp nhất

> Một app GTK3 gom **mọi** cập nhật của BytwX vào một chỗ: gói BytwX tự build (GitHub Release), APT, Flatpak, firmware & ClamAV. Đóng gói thành `bytwx-update` (BytwX-Packages), kèm systemd **user** timer kiểm tra hằng ngày (chỉ báo, **không tự cài**).

## 1.1 mới: nhắc mốc BytwX Restore + bảo vệ sau kernel

- **Trước update lớn** (nhóm APT / Gói BytwX): nếu quá 7 ngày chưa có mốc Timeshift thì
  hỏi "Tạo mốc & tiếp tục / Tiếp tục không tạo mốc / Hủy" (đọc mốc không cần root,
  không nhắc lại nếu đã có mốc gần / không đọc được).
- **Sau update có kernel**: banner nói rõ hướng dẫn khôi phục + nút **Mở BytwX Restore**.
- Thẻ trạng thái có nút **Mở BytwX Restore**; chưa cài Timeshift → empty state +
  nút **Cài Timeshift** (qua pkexec).
- CSS: bỏ qua CSS tối khi theme đang Fluent-Light (tương phản cả sáng lẫn tối).

## 4 nhóm cập nhật (chọn được từng nhóm)

| Nhóm | Làm gì | An toàn |
|---|---|---|
| **Gói BytwX** (`bytwx`) | Lấy Release mới nhất của `BytwDev/BytwX-Packages` (qua GitHub API `releases/latest`), so `update-manifest.json` + version `dpkg` với bản đang cài | **Bắt buộc** có `SHA256SUMS` và mọi `.deb` phải khớp SHA256; thiếu/lệch ⇒ **từ chối cài** nhóm này. Cài bằng `apt-get install -y --allow-change-held-packages` rồi `apt-mark hold` lại các gói BytwX |
| **APT** | `apt-get update` + `apt-get upgrade -y` (tôn trọng gói đang hold) | Gói custom của BytwX đang hold ⇒ không bị bản kho ghi đè |
| **Flatpak** | `flatpak update -y --noninteractive` (nếu đã cài Flatpak) | Bỏ qua an toàn nếu chưa có Flatpak |
| **Firmware & ClamAV** | `freshclam` cập nhật DB virus + `fwupd` refresh/get-updates | Lỗi mạng chỉ ghi nhật ký |

## Giao diện

- **Thẻ trạng thái**: bản BytwX đang cài, Release mới nhất, số gói APT / Flatpak / gói BytwX có bản mới, tuổi DB ClamAV, lần kiểm tra gần nhất.
- **Kiểm tra** / **Cập nhật tất cả** (chỉ theo nhóm được chọn), thanh tiến độ %, nhật ký chi tiết.
- **Tạm ẩn 7 ngày** (`~/.config/bytwx-update/paused-until`): ẩn nhắc cập nhật, không ảnh hưởng việc cập nhật thủ công.
- **Banner khởi động lại** khi có `/var/run/reboot-required` (sau cập nhật kernel/thư viện lõi).
- **Tùy chọn tạo snapshot Timeshift** trước khi cập nhật (nếu đã cài Timeshift).
- **Thẻ Lịch sử APT**: đọc `/var/log/apt/history.log` (20 lần gần nhất).
- Mọi thao tác cần root đều đi qua `pkexec` (polkit).

## Dòng lệnh & systemd user timer

```bash
bytwx-update                 # mở giao diện
bytwx-update --check         # chỉ kiểm tra, in bản tóm tắt (mã thoát 0 = xong)
bytwx-update --check --notify  # kiểm tra + thông báo desktop nếu có cập nhật
```

- `systemd/bytwx-update-check.timer` chạy `bytwx-update-check.service` một lần sau khi đăng nhập (~3 phút) và mỗi ngày, kèm `RandomDelaySec=30min`; `Persistent=true`.
- Unit là **user unit** (`/usr/lib/systemd/user/`), `postinst` của gói bật bằng `systemctl --global enable` (dự phòng: symlink `/etc/systemd/user/timers.target.wants/`).
- Kiểm tra tay: `systemctl --user list-timers 'bytwx-*'`, `systemctl --user start bytwx-update-check.service`, `journalctl --user -u bytwx-update-check.service -n 30`.

## Trạng thái lưu trên máy

| Đường dẫn | Nội dung |
|---|---|
| `~/.config/bytwx-update/paused-until` | Mốc thời gian tạm ẩn nhắc cập nhật |
| `/var/lib/bytwx-update/bytwx-packages.tag` | Tag Release BytwX-Packages đã cài gần nhất (root, ghi qua pkexec) |
| `/usr/share/bytwx-update/` | Nơi tạm chứa `.deb` tải về trước khi cài (dọn sau khi cài) |

## Ranh giới — app KHÔNG làm

- Không tự cài gì khi mở app; timer hằng ngày chỉ chạy `--check --notify`.
- Không cài gói BytwX nếu Release thiếu `SHA256SUMS` hoặc checksum lệch.
- Không gỡ `apt-mark hold` của gói BytwX sau khi cập nhật (luôn hold lại).
- Không thay `bytwx-security` (quét virus/tường lửa) hay `bytwx-center` (thiết bị/dịch vụ/Timeshift).

## Kiểm thử gợi ý

1. LIVE/VM: `bytwx-update --check` → in danh sách cập nhật, không đổi gì trên hệ thống.
2. `systemctl --user list-timers 'bytwx-*'` → thấy `bytwx-update-check.timer` đã bật.
3. Trong GUI: bấm **Kiểm tra** → thẻ trạng thái + nhóm tick sẵn; bỏ tick 1 nhóm → **Cập nhật tất cả** chỉ chạy nhóm còn lại (xem nhật ký).
4. `apt-mark showhold` sau khi cập nhật nhóm BytwX → các gói `bytwx-*`, `mintwelcome` vẫn còn hold.
