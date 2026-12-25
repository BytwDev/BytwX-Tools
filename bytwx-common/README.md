# bytwx-common

Thư viện Python dùng chung cho các ứng dụng BytwX (GTK3 + PyGObject).
Đóng gói thành `python3-bytwx-common` — các app `Depends` một chiều vào thư viện;
thư viện KHÔNG import ngược app.

## Mô-đun

| Mô-đun | Nội dung |
|---|---|
| `proc` | `run_cmd` (timeout + capture) · `pkexec_argv` (root qua ARGV, chặn shell injection) · `run_root_script` (timeout thật: reader thread + killpg, trả 124 khi quá hạn) |
| `systemd` | `is_active` / `is_enabled` / `unit_exists` / `wait_active` (chờ service chạy thật sau `enable --now`) |
| `log` | Ghi log tệp + **redact** tự động giá trị password/token/key trong log |
| `notify` | Thông báo desktop, chạy được cả từ root (tự tìm session bus của user) |
| `i18n` | Chuỗi vi/en + `tr()` — thiếu khóa trả về key, không ném exception |
| `gtkui` | `load_css` Sáng/Tối dùng chung bảng màu Fluent · `make_toast` · `detect_mode` (import gi lười — CLI/test không cần GTK) |

## Quy ước an toàn (bắt buộc khi viết app mới)

1. Dữ liệu người dùng **không nội suy vào chuỗi shell** — dùng `pkexec_argv` / argv.
2. Mã thoát bảo toàn thật — không `; true` che lỗi.
3. Trạng thái N/A (chưa cài / không kiểm tra được) **không tính là đạt**.
4. Chạy lâu phải có timeout thật (`run_root_script`), quá hạn kill cả nhóm tiến trình.

## Kiểm thử

```bash
py -m pytest tests -q        # từ gốc BytwX-Tools
```

## Migration (dần dần, không refactor ồ ạt)

- App mới bắt buộc dùng thư viện. App cũ chuyển dần từng phần (proc → systemd → gtkui),
  mỗi lần chuyển kèm test runtime trên VM.
- Đổi API phá tương thích: tăng MAJOR + giữ nhánh bản cũ 1 vòng phát hành.
