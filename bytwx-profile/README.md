# BytwX Profile 1.0 — Sao lưu & Khôi phục cấu hình cá nhân

Xuất toàn bộ "cá nhân hóa" của BytwX ra **1 file `.tar.gz`** — cài lại máy chỉ cần
nhập lại file này là về đúng setup cũ trong vài phút.

## Gói gồm gì

| Thư mục trong gói | Nội dung |
|---|---|
| `config/` | XFCE (panel, phím tắt, theme, terminal), gtk-3.0/4.0, `bytwx*`, Thunar, fcitx5, autostart, `starship.toml`, `redshift.conf`, `~/.local/share/applications` |
| `layout/` | Bố cục taskbar hiện tại (`bytwx-layout status`) |
| `apps/` | `apt-mark showmanual` + danh sách Flatpak (chỉ tên, không bản) |
| `theme/` | Theme/icon/con trỏ đang dùng |
| `fonts/` | Danh sách font người dùng (không copy file font) |
| `manifest.json` | Danh sách file + SHA256 |

**Không lưu** (an toàn): `.cache`, `.ssh`, `.gnupg`, file có tên chứa
token/secret/password/credential, file > 5 MB.

## Khôi phục an toàn

- Chống tar-slip: chỉ nhận đường dẫn tương đối trong HOME (từ chối `..`, tuyệt đối).
- **Sao lưu đích cũ** vào `~/.local/share/bytwx-profile/backup-<thời-gian>/` trước khi ghi đè.
- Symlink ngoài HOME bị bỏ qua; XFCE được yêu cầu nạp lại sau khôi phục.
- App có trong gói nhưng chưa cài → liệt kê + tạo script `install-apps-*.sh` cạnh
  file profile (không tự cài gì khi bạn không chạy).

## CLI & GUI

```bash
bytwx-profile export [--out file.tar.gz]   # xuất
bytwx-profile import file.tar.gz           # khôi phục
bytwx-profile inspect file.tar.gz          # xem trước
bytwx-profile                              # GUI 3 thẻ: Sao lưu / Khôi phục / Thông tin
```

## Test

1. `bytwx-profile export --out /tmp/test.tar.gz && bytwx-profile inspect /tmp/test.tar.gz`
2. GUI → khôi phục file vừa xuất → kiểm tra panel/phím tắt giữ nguyên, có backup trong `~/.local/share/bytwx-profile/`.
3. Đổi theme → khôi phục lại → theme về như cũ sau khi XFCE nạp lại.
