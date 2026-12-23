# BytwX Restore 1.0 — Quản lý snapshot kiểu Time Machine

Giao diện cực gọn bọc Timeshift của BytwX:

- **1 nút "Lưu mốc hiện tại"** — tạo snapshot ngay (hỏi ghi chú, mặc định
  "Mốc thủ công dd/mm/YYYY HH:MM", gắn tag O = theo yêu cầu).
- **1 nút "Quay về mốc cũ"** — chọn mốc trong danh sách (hiện loại mốc: theo yêu cầu /
  khi boot / hằng ngày…, thời gian, ghi chú), hộp thoại cảnh báo rõ: dữ liệu sau mốc
  sẽ mất, khuyên lưu mốc hiện tại trước; xong có nút khởi động lại.
- Thẻ trạng thái: mốc gần nhất + tuổi; chưa cài Timeshift → empty state + nút cài.
- **Nhắc tự động trước update lớn**: `bytwx-update` gọi CLI bên dưới, nếu quá 7 ngày
  chưa có mốc sẽ hỏi "Tạo mốc & tiếp tục / Tiếp tục không tạo / Hủy".
- `bytwx-notify-watch` cảnh báo khi quá 14 ngày chưa có mốc.

## CLI (cho công cụ khác phối hợp)

```bash
bytwx-restore --check-recent [ngày]      # mã 0 = có mốc trong N ngày (mặc định 7), 1 = không, 2 = chưa cài
bytwx-restore --create-note "ghi chú"    # tạo mốc ngay (root qua pkexec)
bytwx-restore                            # mở GUI
```

## Luồng đề xuất khi cập nhật

1. BytwX Update hỏi tạo mốc → "Tạo mốc & tiếp tục".
2. Cập nhật xong → nếu có kernel/hệ thống lõi: khởi động lại.
3. Nếu máy không vào được BytwX: chọn mốc cũ trong **Timeshift** từ Live USB, hoặc
   mở BytwX Restore trong phiên khôi phục.

## Test

1. `bytwx-restore --check-recent 7` trước/sau khi tạo mốc (mã thoát đổi 1 → 0).
2. GUI: tạo mốc với ghi chú tiếng Việt → danh sách hiện mốc mới nhất ✅.
3. Quay về mốc: chọn mốc → xác nhận → theo dõi log trong phần "Chi tiết".
