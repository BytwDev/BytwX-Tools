# Checklist kiểm thử BytwX Security trên máy ảo (v0.x)

> Chạy sau khi boot ISO có `bytwx-security .deb`. Máy ảo: VirtualBox 2 vCPU / 2,5-3 GB RAM.
> Mọi mục phải có BẰNG CHỨNG (screenshot/log) trước khi đánh dấu pass.

## 0. Chuẩn bị

```bash
sudo apt update
sudo apt install -y clamav clamav-daemon ufw apparmor libnotify-bin
sudo freshclam          # tải DB virus (~200 MB, vài phút)
python3 ~/.bytwx-security/../../usr/bin/bytwx-security --help 2>/dev/null || true
bytwx-security-selftest   # kiểm tra tự động: engine + EICAR + cách ly + khôi phục
```

- [ ] `bytwx-security-selftest` báo `0 fail`

## 1. Phát hiện & xử lý mã độc (EICAR)

- [ ] Mở app → tab Quét virus thấy "Engine: ClamAV ✓" + ngày cập nhật DB
- [ ] Tạo file EICAR trong `~/Downloads`: chạy selftest hoặc:
      `printf 'X5O!P%%@AP[4\\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*' > ~/Downloads/eicar-test.com`
- [ ] "Quét nhanh" → dòng `⚠ ...EICAR...FOUND` xuất hiện trong log
- [ ] Nhấn "Cách ly file nhiễm" → file biến mất khỏi ~/Downloads
- [ ] Tab "Cách ly" hiện entry với đúng vị trí gốc
- [ ] "Khôi phục về vị trí gốc" → file quay lại ~/Downloads
- [ ] "Xóa vĩnh viễn" (tạo lại EICAR trước) → file mất hẳn + entry biến mất

## 2. Lịch quét tự động

- [ ] Tích "Quét /home hằng tuần" → pkexec hiện → bật xong `systemctl status bytwx-quickscan.timer` = active
- [ ] Chạy thử ngay: `sudo systemctl start bytwx-quickscan.service` → thông báo desktop xuất hiện, `/var/log/bytwx-scan-cli.log` có nội dung
- [ ] Bỏ tích → timer inactive

## 3. USB auto-scan

- [ ] Cắm USB có file EICAR → trong ~10 giây có thông báo "⚠ CẢNH BÁO"
- [ ] USB sạch → thông báo "USB an toàn"
- [ ] `/var/log/bytwx-usb-scan.log` ghi đủ

## 4. Chống quét nhầm

- [ ] Quét toàn bộ "/" KHÔNG treo (đã loại /proc /sys /dev) và KHÔNG quét /var/lib/clamav
- [ ] Thêm `^/home/<user>/Music/` vào exclude-dirs.conf → quét nhanh không chạm Music (kiểm chứng: đếm file quét giảm)
- [ ] File ISO >200 MB trong Downloads bị skip nhưng quét vẫn chạy tiếp

## 5. Real-time (nâng cao, bật sau cùng)

- [ ] Bật real-time → dialog cảnh báo RAM → chấp nhận → `systemctl status clamav-daemon` active
- [ ] Sửa file trong /home → có log quét on-access (journalctl -u clamav-daemon)
- [ ] Tắt real-time → khối cấu hình BytwX trong /etc/clamav/clamd.conf bị gỡ sạch

## 6. Quyền & ổn định

- [ ] App chạy bằng user thường, không từng yêu cầu chạy sudo
- [ ] Mọi thao tác root đi qua pkexec (dialog mật khẩu polkit)
- [ ] Đóng app giữa lúc quét → clamscan con không thành zombie (`ps aux | grep clamscan`)
