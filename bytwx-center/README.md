# BytwX Center 0.3 — trung tâm vận hành

> Một app gom các việc thường ngày của BytwX: **Thiết bị**, **Gói việc làm**, **Cài nhanh**, **Cập nhật**, **Dịch vụ nền**, **Khôi phục**, **Hệ thống**. Python 3 + GTK3, giao diện tối Fluent, thao tác quyền qua `pkexec` (không chạy `sudo` trực tiếp).

## Phạm vi từng tab

| Tab | Làm gì | Lệnh dùng |
|---|---|---|
| Thiết bị | Loa mặc định, WiFi on/off, Bluetooth on/off, mở Driver Manager; **đổi bố cục taskbar** Win11 / Docklike / Truyền thống; **bật/tắt hiệu ứng picom** | `pactl`, `nmcli`, `rfkill` (pkexec), `mintdrivers`, `bytwx-layout`, `bytwx-effects` |
| Gói việc làm | 3 gói cài **một chạm** (Dev, Đồ họa & Ảnh, Sáng tạo & Văn phòng) — phần lõi nhẹ có sẵn trong ISO, phần nặng tải khi bấm | `pkexec bytwx-bundles <dev\|graphics\|creator>` (APT + Flatpak/Flathub) |
| Cài nhanh | Cài lẻ app phổ biến (APT + Flatpak) để ISO khỏi phình | `apt-get`, `flatpak` |
| Cập nhật | Nút **Mở BytwX Update** (công cụ hợp nhất, khuyến nghị) + công cụ APT dự phòng + gói BytwX đang hold + cập nhật DB ClamAV | `bytwx-update`, `apt`, `apt-mark`, `freshclam` |
| Dịch vụ | Bật/tắt dịch vụ nền để tiết kiệm RAM (bluetooth, cups, avahi, ModemManager, timer…) | `systemctl` (pkexec) |
| Khôi phục | Tạo/list snapshot Timeshift, mở `timeshift-gtk`, hướng dẫn cứu hộ chroot | `timeshift` (pkexec) |
| Hệ thống | zram + sysctl đã áp, dịch vụ then chốt, dịch vụ lỗi, **GPU (lspci -nnk)**, **sức khỏe SSD/NVMe (SMART)**, nhiệt độ (lm-sensors) | `zramctl`, `systemctl`, `lspci`, `smartctl`, `sensors` |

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
- Không thay thế hoàn toàn APT: tab Cập nhật vẫn giữ công cụ APT dự phòng; việc cập nhật hợp nhất nằm ở `bytwx-update`.

## Lộ trình

- [x] 0.2 — 6 tab: Thiết bị, Cài nhanh, Cập nhật, Dịch vụ, Khôi phục, Hệ thống
- [x] 0.3 — thêm tab "Gói việc làm" (`bytwx-bundles`), đổi bố cục taskbar + bật/tắt picom, GPU + SMART + nhiệt độ, nút mở `bytwx-update`
- [ ] Ghi nhật ký thao tác gần đây; cảnh báo snapshot Timeshift quá cũ
