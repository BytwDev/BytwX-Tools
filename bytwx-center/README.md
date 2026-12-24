# BytwX Settings 0.5 (`bytwx-center`) — trung tâm cài đặt hợp nhất

> Một app GTK3 thay cho BytwX Center kiểu tab cũ: **8 trang** gom toàn bộ việc cài đặt & vận hành BytwX, giao diện **Fluent Dark kiểu Windows 11** (sidebar ~230 px + ô tìm kiếm phía trên + thẻ cài đặt cao 64 px). Quyền root chỉ đi qua `pkexec` (app không chạy `sudo`).

## Giao diện

- **Sidebar** `Gtk.StackSidebar` + **tìm kiếm tức thì** (lọc thẻ theo tiêu đề, mô tả, từ khóa; tự chuyển tới trang đầu tiên có kết quả).
- **SettingsCard**: icon riêng + tiêu đề + mô tả 1 dòng + công tắc / nút / nút `›` ở bên phải; tối đa 1 nút chính (accent `#60cdff`) mỗi trang.
- **Nhật ký kỹ thuật ẩn** trong mục “Xem chi tiết” của từng trang (không bật lên vì lệnh `pactl`/`nmcli`/`systemctl`/`smartctl`… thông thường), chỉ tự mở khi có lỗi.
- Tự chọn bảng màu tối/sáng theo theme GTK đang dùng (`Fluent-Dark` / `Fluent`).

## 8 trang

| Trang | Nội dung chính | Lệnh dùng |
|---|---|---|
| **Trang chủ** | Tổng quan: nút mở Cập nhật, zram, ổ đĩa, bảo mật, khôi phục, công tắc Wi-Fi/Bluetooth, giao diện, hệ điều hành, lối tắt | đọc trạng thái, `nmcli`, `rfkill` |
| **Hệ thống** | Thông tin hệ thống, bật/tắt zram, dịch vụ lỗi (`grub-initrd-fallback`/`grub2-common` trên Live USB được ẩn), GPU & cảm biến, dọn nhân cũ, mở cài đặt XFCE, 7 dịch vụ nền tiết kiệm RAM | `bytwx-prune-kernels`, `systemctl` (pkexec), `lspci`, `sensors` |
| **Cá nhân hóa** | Bố cục taskbar (Win11 / Docklike / Truyền thống), hiệu ứng cửa sổ (nhẹ / mượt / kính mờ), Sáng/Tối, áp lại hình nền, phím tắt, phông chữ, biểu tượng Desktop | `bytwx-layout`, `bytwx-effects`, `bytwx-desktop-fallback`, `bytwx-shortcuts` |
| **Ứng dụng** | 3 gói việc làm cài một chạm (`dev` / `graphics` / `creator`), gỡ ứng dụng, 22 ứng dụng cài nhanh (APT + Flatpak) | `pkexec bytwx-bundles <gói>`, `apt-get`, `flatpak`, `bytwx-uninstaller` |
| **Dọn dẹp & Ổ cứng** | Dọn rác một chạm, phân tích dung lượng, SMART (báo rõ khi chạy máy ảo), dọn nhân cũ, cảm biến nhiệt, dung lượng ổ đĩa | `pkexec bytwx-clean`, `bytwx-analyze-disk`/`baobab`/`ncdu`, `smartctl`, `df` |
| **Cập nhật** | Mở **BytwX Update**, APT kiểm tra/nâng cấp, gói BytwX đang hold, dữ liệu virus ClamAV, lịch sử APT | `bytwx-update`, `apt`, `apt-mark`, `freshclam` |
| **An toàn & Khôi phục** | Mở BytwX Security, công tắc UFW/AppArmor, mốc Timeshift (tạo/list/mở), BytwX Restore, sửa lỗi gói dpkg/APT, hướng dẫn cứu hộ, dọn cache trình duyệt | `ufw`, `systemctl apparmor`, `timeshift`, `bytwx-restore`, `bytwx-security` |
| **Mạng & Tiện ích** | Wi-Fi, kết nối mạng, Bluetooth, Driver Manager, âm thanh ra (sink), DNS một chạm, mã QR Wi-Fi, Quyền riêng tư, Chơi game/Tập trung, OCR/Clipboard/Spotlight/Phím tắt, `bytwx-info --full` | `nmcli`, `nm-connection-editor`, `mintdrivers`, `pactl`, `pavucontrol`, `bytwx-dns`, `bytwx-wifi-qr`, `bytwx-privacy`, `bytwx-boost`, `bytwx-focus`, `bytwx-ocr`, `bytwx-clipboard`, `bytwx-spotlight`, `bytwx-shortcuts` |

## Ba gói việc làm (`bytwx-bundles`)

| Gói | Có sẵn trong ISO (lõi nhẹ) | Một chạm cài thêm (nặng, tải khi cần) |
|---|---|---|
| `dev` | git, curl, build-essential, python3-venv/pip, jq, ripgrep, fd-find, bat, eza, btop, starship | gh, Node.js + npm, Rust (rustc/cargo), Podman, VS Code (Flatpak) |
| `graphics` | thumbnail HEIC/WebP/RAW, font tiếng Việt, trình xem ảnh | GIMP, Inkscape, Krita, Darktable |
| `creator` | — | OnlyOffice, LocalSend, Mission Center (Flatpak); OBS Studio, Kdenlive, Audacity (APT) |

Gói nào không có trong kho sẽ **cảnh báo và bỏ qua**, không làm gãy cả gói. Muốn chạy tay: `sudo bytwx-bundles dev`.

## Ranh giới — app KHÔNG làm

- Không tắt dịch vụ then chốt (NetworkManager/pipewire/dbus/lightdm) — chỉ hiển thị; dịch vụ thừa đã được xử lý lúc build (`BytwX-OS/scripts/customize.sh`).
- Không tự cài gì khi mở app: mọi thao tác cài đặt đều sau khi người dùng bấm và xác nhận.
- Không thay thế hoàn toàn APT: trang Cập nhật vẫn giữ công cụ APT dự phòng; việc cập nhật hợp nhất nằm ở `bytwx-update`.
- Không đọc SMART trên máy ảo (báo rõ thay vì hiện số liệu giả).

## Lộ trình

- [x] 0.2 — 6 tab: Thiết bị, Cài nhanh, Cập nhật, Dịch vụ, Khôi phục, Hệ thống
- [x] 0.3 — thêm tab “Gói việc làm” (`bytwx-bundles`), đổi bố cục taskbar + bật/tắt hiệu ứng, GPU + SMART + nhiệt độ
- [x] 0.4 — 8 tab: tách Giao diện, An toàn & Khôi phục, Mạng & Tiện ích
- [x] 0.5 — viết lại thành **BytwX Settings**: sidebar + tìm kiếm + 8 trang thẻ cài đặt, nhật ký ẩn, tiếng Việt tự nhiên, giữ đủ chức năng 0.4

## Phiên bản 0.6 (BytwX Settings)

- Thanh trên: nút ← quay lại, nhãn **Cài đặt**, ô **Tìm cài đặt** bo tròn căn giữa (tìm trong mọi hàng của 12 mục và trang con).
- Sidebar: ảnh đại diện tròn + tên tài khoản cục bộ + **12 mục icon màu** (không đóng hộp viền vuông):
  Trang chủ · Hệ thống · Bluetooth và thiết bị · Mạng và internet · Cá nhân hoá · Ứng dụng · Tài khoản · Thời gian và ngôn ngữ · Chơi trò chơi · Trợ năng · Quyền riêng tư và bảo mật · BytwX Update.
- Trang con có **breadcrumb** (vd `Hệ thống › Màn hình`) + nút ←; nút ← trên thanh trên quay lại trang trước.
- Trang chủ: xem trước màn hình + hình nền, lời chào, trạng thái Mạng/Cập nhật, lưới 2 cột **Cài đặt được đề xuất** + **Gói ứng dụng BytwX**, 6 mẫu theme Fluent + **Chế độ màu Sáng/Tối**.
- Trang con thật: Màn hình (độ sáng, ánh sáng ban đêm, ICC SDR, tỉ lệ, độ phân giải), Âm thanh (loa, micrô, nghe thử micrô 5 giây, trộn âm lượng từng ứng dụng), Nguồn (Cân bằng/Hiệu năng/Tiết kiệm pin, hẹn giờ), Lưu trữ (thanh dung lượng SSD, tự động dọn tệp tạm, dọn ngay), Khắc phục sự cố, Phục hồi (Timeshift), Bảng tạm, Giới thiệu, Máy in và máy quét (CUPS/thêm máy in/quét), Thiết bị di động (LocalSend + mở cổng 53317), Chuột/Bàn phím/USB, Wi-Fi (quét + nhập mật khẩu), Tường lửa, Ứng dụng đã cài/Mặc định/Khởi động/Ứng dụng Windows (.exe), Múi giờ/Ngôn ngữ/Kiểu gõ/Giọng nói (eSpeak NG), Trợ năng 5 nhóm, Quyền riêng tư (Camera/Micrô/Tường lửa/Flatseal/Chẩn đoán), BytwX Update (hero **Bạn đã cập nhật**, kiểm tra bản cập nhật, **Lịch sử cập nhật** đọc từ `~/.config/bytwx-update/history.json`, **Tùy chọn nâng cao**: tự kiểm tra mỗi ngày, không tự khởi động lại, xác minh SHA-256 luôn bật, tạo mốc khôi phục trước khi cập nhật, tạm dừng nhắc 7 ngày).
- Giao diện Sáng/Tối theo đúng bảng màu Fluent: Sáng nền `#f3f3f3`, hàng `#fbfbfb`, viền `rgba(0,0,0,0.065)`, nhấn `#0067c0`; Tối nền `#202020`, hàng `#2b2b2b`, viền `rgba(255,255,255,0.065)`, nhấn `#60cdff`.
- Phông chữ hệ thống **Be Vietnam Pro** (Terminal giữ JetBrains Mono); trang `Cá nhân hoá › Phông chữ` cho đổi cỡ ngay.
- `Hệ thống › Máy in và máy quét` có gạt bật/tắt **Tìm thiết bị trong mạng (Avahi)** và **Tự dò máy in Wi-Fi (cups-browsed)**.
- Cổng LocalSend (53317) chỉ mở trong mạng nội bộ (192.168.0.0/16, 10.0.0.0/8, 172.16.0.0/12).
- Mọi thông báo đều là tiếng Việt tự nhiên; không có AI, không đổ raw output terminal ra giao diện (log kỹ thuật ẩn trong “Xem chi tiết kỹ thuật”, tự mở khi có lỗi).
