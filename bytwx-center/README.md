# BytwX Center — trung tâm vận hành

> Một app gom 3 thành phần của distro: **Device Management**, **Update Manager (phần package BytwX)**, **Recovery** + tab trạng thái **System Integration**. Python 3 + GTK3, cùng họ với `security/`.

## Phạm vi từng tab

| Tab | Làm gì | Đệm lệnh |
|---|---|---|
| Thiết bị | Loa mặc định, WiFi on/off, Bluetooth on/off, mở trình quản lý driver | `pactl`, `nmcli`, `rfkill` (pkexec), `mintdrivers` |
| Cập nhật | `apt-get update` → đếm gói upgradable → nâng cấp có xác nhận; xem gói bị hold | `apt`, `apt-mark` (pkexec) |
| Khôi phục | Tạo/list snapshot Timeshift, mở `timeshift-gtk`, hướng dẫn cứu hộ chroot | `timeshift` (pkexec) |
| Hệ thống | zram + sysctl đã áp, dịch vụ then chốt đang chạy, đếm dịch vụ lỗi | `zramctl`, `systemctl --failed` |

## Ranh giới — app KHÔNG làm

- Không tắt dịch vụ then chốt (NetworkManager/pipewire/dbus/lightdm) — chỉ hiển thị; việc tắt dịch vụ thừa là việc của `BytwX-OS/scripts/customize.sh` lúc build.
- Không thay thế `mintupdate`/`mintinstall` cho thao tác hàng ngày — phần "hệ thống" vẫn dùng tool Mint; tab Cập nhật ở đây tập trung vào **package BytwX** (hold/kiểm soát ghi đè).

## Lộ trình

- [x] 4 tab chức năng cơ bản
- [ ] Ghép danh sách gói BytwX từ Releases (fetch metadata) vào tab Cập nhật
- [ ] Thông báo khi có snapshot quá cũ (systemd timer + notify)
