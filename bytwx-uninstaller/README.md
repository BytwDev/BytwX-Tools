# BytwX Uninstaller 1.0 — Gỡ app sạch rác

Gỡ ứng dụng **kèm dọn cấu hình/cache còn sót**, sắp xếp theo dung lượng để dễ giải
phóng ổ 240 GB.

## Cách hoạt động

- Nguồn danh sách: app trong menu (`*.desktop` → map sang gói bằng `dpkg -S`) +
  gói APT cài tay (`apt-mark showmanual`) + app Flatpak.
- **Sắp mặc định: dung lượng lớn → nhỏ** (gói + dữ liệu cấu hình/cache đo bằng `du`).
- Ô tìm kiếm + lọc theo nguồn; nhãn tổng "Đã chọn: N app · ~X GB sẽ giải phóng".
- Hộp thoại gỡ có 2 tùy chọn: "Dọn cả cấu hình/cache còn sót trong HOME" và
  "Gỡ cả gói phụ thuộc không còn dùng (autoremove)".
- Dọn dữ liệu chỉ đụng **đường dẫn tường minh trong bảng map** (`~/.mozilla`,
  `~/.config/Code`, `~/.var/app/<flatpak-id>`…) — không xóa bừa ngoài map,
  không xóa symlink.
- **Gói hệ thống thiết yếu bị khóa** (không tick được): `linux-*`, `systemd*`, `xfce4*`,
  `apt`, `dpkg`, `bash`, `network-manager`, `lightdm`, `grub`, `bytwx-*`, `mintwelcome`,
  `polkit`, `pipewire*`, `fonts-*`, `language-pack-*`, `linuxmint*`, `mint*`…
- Gỡ APT dùng `apt-get purge -y` (dọn cả cấu hình hệ thống của gói) qua `pkexec`;
  Flatpak dùng `flatpak uninstall -y` (+ `--delete-data` khi chọn dọn dữ liệu).

## CLI

```bash
bytwx-uninstaller --list    # danh sách app + dung lượng, sắp lớn → nhỏ (không cần root)
```

## Test

1. `bytwx-uninstaller --list` — xem app nào đang ăn nhiều nhất.
2. Gỡ 1 app nhỏ tự cài (vd trong máy test) → kiểm tra `dpkg -l | grep <tên>` trống
   và thư mục cấu hình trong HOME đã bị dọn.
3. Gói hệ thống (vd `xfce4-panel`) phải hiện xám + không tick được.
