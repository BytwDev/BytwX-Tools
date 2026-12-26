# BytwX — Lộ trình tính năng (đối chiếu đề xuất audit)

> Trạng thái cập nhật: sau audit P0/P1 (debs v0.9.3). Đánh dấu: ✅ xong · 🔨 đang làm ·
> 📋 lên kế hoạch · ⛔ đã quyết KHÔNG làm (kèm lý do).

## 1. BytwX Store — Kho ứng dụng 🔨 (ưu tiên cao nhất)

**Điều kiện tiên quyết — ĐÃ KIỂM CHỨNG (26/12/2026):** `mintinstall` (Software Manager
của Mint) **còn nguyên trong ISO v0.2.2** — kiểm tra trực tiếp squashfs:
`/usr/bin/mintinstall` + `/usr/lib/linuxmint/mintinstall/mintinstall.py` (135 KB) +
`apt_flatpak_match_data.info`. `packages-remove.txt` để trống nên nó vẫn được cài.

→ **Quyết định: tùy biến/rebrand mintinstall thay vì viết lại từ đầu** (đúng khuyến nghị):
- Rebrand: tên "BytwX Store", logo, slide chào mừng, bỏ nhắc Mint.
- Thêm khối thông tin **nguồn + độ tin cậy** cho từng app (APT chính thức / Flatpak /
  Flathub — hiển thị "Nguồn chính thức · Đã xác minh"), phiên bản + giấy phép + dung lượng.
- Không đụng engine (cache, apt/flatpak backend đã hoàn thiện của Mint).

## 2. python3-bytwx-common — Thư viện dùng chung ✅ (bản 0.1.0 đã có)

- Mã nguồn: `BytwX-Tools/bytwx-common/` · Đóng gói: `python3-bytwx-common` (deb).
- Mô-đun: `proc` (argv + timeout thật + killpg) · `systemd` (`wait_active`) ·
  `log` (redact) · `notify` (bus cho root) · `i18n` (vi/en) · `gtkui` (CSS Fluent + toast).
- Test: `tests/test_common_proc.py` (19+ pass; test POSIX skip trên Windows).
- **Quy tắc nâng cấp**: semver; app mới bắt buộc dùng; app cũ chuyển DẦN từng phần
  (proc → systemd → gtkui) kèm test VM; phá API tăng MAJOR, giữ nhánh cũ 1 vòng.

## 3. BytwX Permissions — Trung tâm quyền ứng dụng 📋 (ưu tiên trung bình)

- **Triển khai Flatpak trước**: `flatpak permission-*` + metadata `--filesystem`/
  `--device`/`--socket` — cơ chế rõ ràng, có thể liệt kê + thu hồi thật.
- App APT truyền thống: chỉ **cảnh báo** (không có cơ chế quản quyền thật) — hiển thị
  rõ sự khác biệt trong UI, không giả vờ kiểm soát được.
- Tích hợp vào BytwX Center › Quyền riêng tư & bảo mật, không làm app riêng.

## 4. BytwX Welcome — Thiết lập ban đầu kiểu Windows 🔨 (ưu tiên trung bình)

- Không viết mới: **nâng bytwx-firstboot hiện có** thành luồng 7 bước theo đề xuất
  (ngôn ngữ/bàn phím → driver → cập nhật → bảo mật → sao lưu → chọn app → giới thiệu),
  tái dùng: root script có sẵn (BYTWX-TASK results), BytwX Restore (snapshot),
  bytwx-bundles (chọn app), bytwx-layout/effects.
- Đã có nền: kết quả từng tác vụ 4 trạng thái + không mark_done khi lỗi (v0.9.3).

## 5. Thư viện hệ thống — chốt phương án

| Thành phần | Quyết định |
|---|---|
| GTK3 + PyGObject | ✅ Giữ làm nền tảng (đang dùng) |
| GTK4 / libadwaita | 📋 Chỉ khi có app mới thật sự cần — KHÔNG chuyển ồ ạt (trộn toolkit làm mất nhất quán) |
| Qt5/Qt6 GTK platform theme | ✅ Đã có (packages-optional) |
| XDG Desktop Portal | 📋 Kiểm tra + hoàn thiện trong đợt Permissions (Flatpak phụ thuộc nó) |
| Ayatana AppIndicator | 📋 Tùy chọn — chỉ khi cần icon khay cho app mới |
| python3-bytwx-common | ✅ Đang phát triển (0.1.0) |

## 6. ĐÃ QUYẾT KHÔNG LÀM ⛔ (tránh trùng lặp + phình ISO)

- ⛔ App dọn RAM / tăng FPS (earlyoom + zram + power-profiles đã đảm nhiệm).
- ⛔ Trình quản lý tác vụ thêm nữa (xfce4-taskmanager đã có).
- ⛔ App dọn rác thêm (bytwx-clean đã có).
- ⛔ Nới packages-optional/add cho "đủ danh sách" — chỉ thêm khi có nhu cầu thật
  (ISO giữ dung lượng; mọi gói thêm phải qua `CORE` hoặc optional có lý do).

## 7. Compositor theo profile phần cứng ✅ (đã có — hoàn thiện dần)

| Profile | bytwx-effects | Điều kiện |
|---|---|---|
| Lite | light (xfwm4) | VM / máy yếu — **tự phát hiện** (systemd-detect-virt) |
| Balanced | smooth (picom 150ms) | máy thật / CPU yếu vẫn chạy (auto) |
| Fluent | blur (picom + dual_kawase) | chọn tay; blur chỉ 4 lớp (terminal/panel/notify/Whisker) |

Đã có: crash recovery (picom chết → về xfwm4), VM guard, override
`BYTWX_EFFECTS_ALLOW_VM=1`. Còn thiếu: benchmark frame time (lên kế hoạch).

## 8. Xfwl4 (Xfce 4.22 Wayland) — thử nghiệm NHÁNH RIÊNG, chưa chuyển mặc định

Xfce 4.22 Pre1 (12/2026) có xfwl4 4.21.2; stable dự kiến 02/2027 (lịch dự kiến).
Checklist trước khi chuyển mặc định: panel/tray · Fcitx5-Unikey · chụp màn hình
(Flameshot) · khóa màn hình · NVIDIA/Intel/AMD · Qt/Electron · VirtualBox · recovery.
Giữ X11 + xfwm4 + picom là session mặc định đến khi checklist xanh.

## 9. Build đáng tin — đã có / kế hoạch

| Trụ | Trạng thái |
|---|---|
| Provenance | ✅ build-manifest.json (commit OS/Desktop, tag Packages, SHA256 theme/icon/font + ISO gốc) |
| SBOM | ✅ SBOM-packages.txt (dpkg-query toàn bộ rootfs) kèm Release |
| Checksums | ✅ SHA256SUMS ISO + .deb; ký minisign khi có secret `MINISIGN_KEY` |
| Reproducibility | ✅ sources.lock ghim nguồn (Desktop + theme/icon + Packages release) |
| Smoke test QEMU (boot BIOS/UEFI) | 📋 kế hoạch — script chạy cục bộ trước mỗi phát hành |
| Upgrade test (v0.2.3 → v0.2.4 qua bytwx-update) | 📋 kế hoạch — kênh update đã có manifest mọi Release |

## 10. Việc nền còn treo (liên quan các mục trên)

- [x] Build + phát hành ISO **v0.2.4** (kèm build-manifest + SBOM).
- [ ] Thêm secret `MINISIGN_KEY` → Release có `SHA256SUMS.sig` (hạ tầng đã sẵn sàng).
- [ ] Chụp bộ 26 screenshot theo `BytwX-OS/docs/UI-TEST-CHECKLIST.md` (bằng chứng runtime).
- [ ] Quyết định taskbar Light Mode (sáng hiện tại vs tối brand) + login ẩn user.
