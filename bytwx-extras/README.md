# bytwx-extras

Bộ tiện ích hằng ngày của BytwX. Mọi script chạy với quyền người dùng (riêng Camera/Bluetooth/DNS hỏi qua pkexec); thiếu công cụ nền thì hiện thông báo hướng dẫn, không văng lỗi terminal.

## Công cụ và phím tắt

| Công cụ | Chức năng | Gọi từ |
|---|---|---|
| `bytwx-snap` | Chia cửa sổ: 2 cột, 3 cột, 60/40 | `Super + Z` |
| `bytwx-widgets` | Thời tiết (mặc định Hà Nội), Lịch, RAM/SSD/Pin — không chạy nền | `Super + Shift + W` hoặc launcher góc trái |
| `bytwx-exe-helper` | Trợ lý mở tệp .exe: OnlyOffice, Photopea, Bottles, Steam | Nhấp đúp tệp .exe |
| `bytwx-record-screen` | Ghi màn hình vào `~/Videos/BytwX-Recordings` | Menu ứng dụng |
| `bytwx-clipboard` | Lịch sử clipboard | `Super + V` |
| `bytwx-spotlight` | Tìm kiếm nhanh: app, tệp, phép tính | `Alt + Space` |
| `bytwx-ocr` | Lấy chữ từ vùng màn hình | `Super + Shift + O` |
| `bytwx-boost` | Chế độ chơi game (hiệu năng cao, tắt hiệu ứng) | `bytwx-boost toggle` |
| `bytwx-focus` | Tập trung: tắt thông báo 25/50 phút | `bytwx-focus on 25` |
| `bytwx-nightlight` | Ánh sáng đêm tự động 19:00 → 06:00 | Timer user |
| `bytwx-dns` | Đổi DNS: default / cloudflare / quad9 / adguard | `bytwx-dns set cloudflare` |
| `bytwx-wifi-qr` | Mã QR chia sẻ Wi-Fi | Menu ứng dụng |
| `bytwx-privacy` | Công tắc Micrô / Camera / Bluetooth | GUI |
| `bytwx-shortcuts` | Thẻ phím tắt | `Super + /` |
| `bytwx-analyze-disk` | Phân tích dung lượng ổ | GUI |
| `bytwx-notify-watch` | Cảnh báo nhẹ: ổ đầy, CPU nóng, DB bảo vệ cũ | Timer user |
| `bytwx-thunar-actions` | Xử lý chuột phải trong Thunar | `uca.xml` |

## Timer user

- `bytwx-nightlight.timer` — mỗi 10 phút.
- `bytwx-notify-watch.timer` — mỗi giờ, mỗi loại cảnh báo tối đa 1 lần/ngày.

Kiểm tra: `systemctl --user list-timers 'bytwx-*'`

## Test nhanh

```bash
bytwx-snap 2col
bytwx-dns status
bytwx-privacy status
bytwx-notify-watch --dry-run
bytwx-shortcuts --cli
```
