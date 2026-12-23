# BytwX Clean 0.2 — Dọn rác 1 chạm

7 mục dọn an toàn (không đụng dữ liệu cá nhân), chọn từng mục rồi "Dọn ngay"
(thao tác root qua `pkexec`, có spinner + log + so sánh `df` trước/sau):

| Mục | Làm gì |
|---|---|
| APT cache | Xóa `.deb` đã tải trong `/var/cache/apt/archives` |
| Gói thừa + kernel cũ | `apt-get autoremove --purge` (giữ kernel đang chạy) |
| Log journald quá hạn | Giữ tối đa 100 MB / 14 ngày |
| Log nén cũ | Xóa file `.gz`/`.old`/`*.1` trong `/var/log` cũ hơn 30 ngày |
| Coredump cũ | Xóa dump app crash trong `/var/lib/systemd/coredump` |
| Thumbnail cache | Xóa ảnh thu nhỏ trong `~/.cache/thumbnails` |
| Rác thư mục tạm | Xóa mục cũ hơn 7 ngày trong `/tmp`, `/var/tmp` |

## 0.2 mới

- Nút **"Phân tích dung lượng ổ đĩa"** — mở `bytwx-analyze-disk` (baobab → ncdu → du);
  thiếu công cụ hiện hướng dẫn `sudo apt install baobab`.
- Spinner + khóa nút khi đang dọn; hoàn tất có dòng `df -h /` sau cùng.
- Cảnh báo đỏ khi ổ còn **< 10% trống** (mở app là thấy ngay).
- CSS: bỏ qua CSS tối khi theme đang là Fluent-Light (tương phản cả sáng lẫn tối).

## CLI

```bash
sudo bytwx-clean --cli    # chạy tất cả mục qua terminal (không GUI)
```

## Test

1. Mở GUI → mọi mục tick sẵn; bấm "Phân tích dung lượng" (cần baobab/ncdu hoặc bytwx-extras).
2. Dọn ngay → log từng mục + mã thoát + `df` trước/sau.
