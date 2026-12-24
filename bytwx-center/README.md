# bytwx-center — Cài đặt BytwX

Ứng dụng GTK3, 12 mục kiểu Windows 11, trang con có breadcrumb. Chạy `bytwx-center` (phím `Super + I`).

## 12 mục

Trang chủ · Hệ thống · Bluetooth và thiết bị · Mạng và internet · Cá nhân hoá · Ứng dụng · Tài khoản · Thời gian và ngôn ngữ · Chơi trò chơi · Trợ năng · Quyền riêng tư và bảo mật · BytwX Update.

Mỗi mục có các trang con thật: Màn hình, Âm thanh, Nguồn, Lưu trữ, Máy in và máy quét, Wi-Fi, Tường lửa, Hình nền, Phông chữ, Ứng dụng mặc định, Múi giờ, Kiểu gõ Telex/VNI, Lịch sử cập nhật…

## Giao diện

- Sáng / Tối đồng bộ, đổi nhanh ở `Cá nhân hoá › Màu Sáng / Tối` hoặc nút gạt ở Trang chủ.
- Ô "Tìm cài đặt" trên cùng — lọc mọi hàng của cả 12 mục.
- Phông chữ hệ thống **Be Vietnam Pro** (Terminal giữ JetBrains Mono).
- Thông báo tiếng Việt tự nhiên; log kỹ thuật ẩn trong "Xem chi tiết kỹ thuật", chỉ mở khi có lỗi.

## Mã bản vá

Bản vá của dòng `v0.1` có dạng `BX01.YYYYMMDD.NN`; máy cũ còn lưu mã `BX010xx` vẫn đọc và hiển thị bình thường.

## Cấu trúc mã nguồn

File `bytwx-center` ghép từ các phần: lõi (cửa sổ, sidebar, hàng, tìm kiếm) + 4 mixin trang (`PagesMixin1–4`) + điểm vào. Sửa xong chạy:

```bash
python3 -m py_compile bytwx-center/bytwx-center
```
