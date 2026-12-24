# bytwx-extras — bộ tiện ích UX hằng ngày (kiểu Windows 11 + PowerToys)

Gói `bytwx-extras` gom các script nhỏ để dùng máy tiện hơn mỗi ngày. Mọi script
**chỉ chạy với quyền người dùng** (riêng camera/bluetooth/dns hỏi qua `pkexec`), thiếu
công cụ nền thì **bắn thông báo hướng dẫn cài**, không bao giờ văng lỗi terminal.

## Danh sách script (cài vào `/usr/bin`)

| Script | Chức năng | Gọi từ đâu |
|---|---|---|
| `bytwx-clipboard` | Lịch sử clipboard — chọn dán lại | Phím **Super + V** (cần `xfce4-clipman-plugin` hoặc `copyq`) |
| `bytwx-spotlight` | Tìm kiếm nhanh kiểu Spotlight: app, cửa sổ, tệp, tính `25*48`, chạy lệnh (`> ping`) | Phím **Alt + Space** (cần `rofi`) |
| `bytwx-spotlight-mode` | Script-mode của rofi (gọi bởi `bytwx-spotlight`, không gọi trực tiếp) | — |
| `bytwx-ocr` | Chọn vùng màn hình → lấy chữ (Việt/Anh) vào clipboard | Phím **Super + Shift + O** (cần `tesseract-ocr`, `tesseract-ocr-vie`) |
| `bytwx-boost` | Chế độ Game/Hiệu năng: performance + tắt picom + không làm phiền, tắt trả lại như cũ | `bytwx-boost toggle` / nút trong Center |
| `bytwx-focus` | Chế độ Tập trung: tắt thông báo 25/50 phút rồi tự bật lại | `bytwx-focus on 25` |
| `bytwx-nightlight` | Ánh sáng đêm tự động 19:00 → 06:00 (redshift), có `on/off/temp/auto/status` | Timer user `bytwx-nightlight.timer` (mỗi 10 phút) |
| `bytwx-dns` | Đổi DNS 1 chạm: `default | cloudflare | quad9 | adguard` | `bytwx-dns status` / `set cloudflare` |
| `bytwx-wifi-qr` | Mã QR chia sẻ Wi-Fi đang kết nối (điện thoại quét là vào mạng) | Menu ứng dụng (cần `qrencode`) |
| `bytwx-privacy` | Công tắc Micro / Camera / Bluetooth | `bytwx-privacy` (GUI) / `status` |
| `bytwx-thunar-actions` | Xử lý chuột phải Thunar: quét virus, VS Code, đổi ảnh, dung lượng, copy path, LocalSend, nén zip/7z | `~/.config/Thunar/uca.xml` (repo BytwX-Desktop) |
| `bytwx-notify-watch` | Cảnh báo nhẹ nhàng: ổ < 10%, CPU > 85°C, DB ClamAV cũ, chưa có snapshot — tối đa 1 lần/ngày/loại | Timer user `bytwx-notify-watch.timer` (mỗi giờ) |
| `bytwx-shortcuts` | Thẻ tra cứu phím tắt BytwX | Phím **Super + /**, hoặc menu |
| `bytwx-analyze-disk` | Phân tích dung lượng ổ (baobab → ncdu → du) | `bytwx-analyze-disk` / nút trong Clean |

## Systemd user timer (cài vào `/usr/lib/systemd/user`, bật qua postinst)

- `bytwx-nightlight.timer` — gọi `bytwx-nightlight --auto` mỗi 10 phút (lưu state, không gọi redshift lặp).
- `bytwx-notify-watch.timer` — gọi `bytwx-notify-watch` mỗi giờ (mỗi loại cảnh báo tối đa 1 lần/ngày).

Kiểm tra: `systemctl --user list-timers 'bytwx-*'`

## Gói phụ thuộc (apt)

Cần thiết: `rofi`, `tesseract-ocr`, `tesseract-ocr-vie`, `xclip`, `qrencode`,
`redshift`, `xfce4-clipman-plugin`, `libnotify-bin`.
Tùy chọn: `xdotool`/`wmctrl` (Spotlight chuyển cửa sổ), `imagemagick` (đổi ảnh),
`zip`, `p7zip-full` (nén), `baobab`/`ncdu` (phân tích ổ), `zenity` (hộp thoại), `network-manager` (DNS/QR).

## Test nhanh

```bash
bytwx-spotlight-mode "25*48"        # có dòng "= 1200 (bấm Enter để copy)"
bytwx-dns status                    # xem DNS hiện tại
bytwx-privacy status                # micro/camera/bluetooth
bytwx-nightlight status             # trạng thái ánh sáng đêm
bytwx-notify-watch --dry-run        # xem sẽ cảnh báo gì (không gửi)
bytwx-focus on 1 && bytwx-focus off # bật rồi tắt trong 1 phút
bytwx-shortcuts --cli               # in bảng phím tắt
```

## Công cụ mới (0.6)

- `bytwx-widgets` (+ `bytwx-widgets.desktop`, launcher góc trái thanh tác vụ, Super + Shift + W): bảng tiện ích **Thời tiết** (wttr.in, mặc định **Hà Nội** — đổi thành phố bằng file `~/.config/bytwx/widgets-city`), **Lịch** tháng có nút chuyển tháng, **RAM/SSD/Pin** — không chạy nền khi đóng.
- `bytwx-snap` (+ `bytwx-snap.desktop`, Super + Z): hộp chọn bố cục **Hai cột (50/50) · Ba cột (33/33/33) · Cửa sổ chính + phụ (60/40)** dùng `wmctrl` trên xfwm4, xếp đúng **bàn làm việc hiện tại**; cũng chạy `bytwx-snap 2col|3col|60`.
- `bytwx-exe-helper` (+ desktop MimeType cho `.exe`): trợ lý mở tệp Windows — Office → OnlyOffice/Office Web, Photoshop → Photopea/GIMP, ứng dụng nhỏ → Bottles, Steam → Proton + GameMode.
- `bytwx-record-screen` (+ desktop): bật/dừng ghi màn hình bằng `ffmpeg` vào `~/Videos/BytwX-Recordings`, không cần daemon.
