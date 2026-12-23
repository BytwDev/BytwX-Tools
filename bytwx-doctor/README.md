# BytwX Doctor 1.0 — Chẩn đoán & tự sửa 1 chạm

Kiểm tra nhanh các lỗi hay gặp trên BytwX; mỗi lỗi có **1 nút "Tự sửa"** (chạy qua
`pkexec`, hỏi quyền quản trị khi cần). App chỉ **kiểm tra** khi mở — không tự sửa gì.

## 7 mục chẩn đoán

| Mục | Kiểm tra | Nút "Tự sửa" làm gì |
|---|---|---|
| APT/DPKG bị kẹt | Tiến trình apt/dpkg đang chạy, lock còn sót, gói dở cài | Xóa lock (chỉ khi không có tiến trình apt) + `dpkg --configure -a` + `apt-get -f install` |
| Dịch vụ hệ thống lỗi | `systemctl --failed` | `reset-failed` + thử restart từng unit |
| Ổ đĩa đầy | `df -P /` ≥ 80% cảnh báo, ≥ 90% lỗi | Dọn APT cache, log journald, autoremove, thumbnail; hiển thị dung lượng sau |
| Mất DNS/mạng | Default route, ping 1.1.1.1, phân giải tên miền | Restart NetworkManager, ghi lại resolv.conf (1.1.1.1 + 9.9.9.9) khi DNS hỏng |
| Lỗi âm thanh | pipewire/pulseaudio active, sink mặc định, mute/volume | Restart dịch vụ âm thanh, mở tiếng, volume 50% |
| Sai quyền home | Chủ sở hữu/quyền `/home/*`, `~/.config`, `~/.Xauthority` | `chown`/`chmod` lại đúng chủ user |
| DB ClamAV thiếu/cũ | Tuổi `daily.cvd/cld` > 7 ngày hoặc chưa có | Bật `clamav-freshclam` / chạy `freshclam` |

## Trạng thái & màu

- ✓ xanh = ổn · ⚠ vàng = cần chú ý · ✗ đỏ = có lỗi · – xám = không áp dụng.
- Nút "Tự sửa" chỉ bật khi mục đang có vấn đề; sửa xong tự kiểm tra lại.

## CLI

```bash
bytwx-doctor --check   # in tóm tắt trạng thái (không sửa gì), không cần GUI
```

## Test

1. `bytwx-doctor --check` — xem tóm tắt trong terminal.
2. Mở app → bấm "Kiểm tra lại" → mọi mục phải có màu + mô tả rõ.
3. Tạo lock giả: `sudo touch /var/lib/dpkg/lock-frontend` (không có tiến trình apt) → mục APT báo lỗi → bấm "Tự sửa" (hỏi pkexec) → xong tự kiểm tra lại báo ổn.
