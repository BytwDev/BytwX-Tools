# BytwX-Tools

> Mã nguồn công cụ riêng của Bytw và các công cụ Mint đã sửa. Repo này **chỉ chứa mã nguồn** — đóng gói `.deb` và CI build nằm ở `BytwX-Packages`.

## Cấu trúc (sẽ lớn dần theo lộ trình)

```text
BytwX-Tools/
├── mintwelcome/     # BytwX Welcome — màn hình chào mừng 5 thẻ (gói mintwelcome, thay bản Mint)
├── security/        # BytwX Security — "Defender" của BytwX (GUI quét ClamAV + ufw + AppArmor)
├── bytwx-center/    # BytwX Settings 0.5 — trung tâm cài đặt hợp nhất (sidebar + tìm kiếm + 8 trang
│                    #   thẻ cài đặt kiểu Windows 11): Trang chủ / Hệ thống / Cá nhân hóa / Ứng dụng /
│                    #   Dọn dẹp & Ổ cứng / Cập nhật / An toàn & Khôi phục / Mạng & Tiện ích
├── bytwx-update/    # BytwX Update 1.2 — cập nhật HỢP NHẤT: gói BytwX (GitHub Release + SHA256SUMS +
│                    #   update-manifest.json BX0100x), APT, Flatpak, firmware & ClamAV; user timer
├── bytwx-firstboot/ # BytwX First Boot 0.3 — trợ lý 4 bước sau khi cài lên máy thật
├── bytwx-info/      # BytwX Info 0.2 — bảng thông tin terminal (thêm GPU, SMART, TCP, EarlyOOM)
├── bytwx-clean/     # BytwX Clean — dọn rác 1 chạm
└── <tool-khác>/     # mintdesktop, mintsources, mintupdate... khi có nhu cầu
```

> Giao diện & tiện ích không cần đóng gói `.deb` (`bytwx-layout`, `bytwx-effects`,
> `bytwx-desktop-fallback`, `picom.conf`, `layouts/*.xml`, `cursors/BytwX-Cursor-*`) nằm ở
> `BytwX-Desktop`; `BytwX-OS/scripts/build.sh` + `customize.sh` cài chúng vào rootfs.

## Quy tắc làm việc

1. **Clone gốc tham chiếu** vào `vendor/` (gitignored): `git clone --depth 1 https://github.com/linuxmint/mintwelcome.git vendor/mintwelcome`
2. Copy mã nguồn gốc ra thư mục tool (`mintwelcome/`), rồi sửa trên bản copy đó — vendor giữ làm bản đối chiếu khi upstream cập nhật.
3. Khi sửa xong: tạo/ cập nhật gói trong `BytwX-Packages/packages/<tên-tool>/debian/` → CI tự build `.deb` → đẩy lên Releases → `BytwX-OS` nạp vào khi build ISO.

## Repo Mint gốc đã tải về `vendor/` (cục bộ, gitignored) — đủ 32 repo theo danh sách đã kiểm chứng

**Công cụ tiện ích (ưu tiên sửa trước):**

| Repo | Dung lượng | Ghi chú |
|---|---|---|
| `mintwelcome` | 0,3 MB | Công cụ đầu tiên sẽ sửa |
| `mintdesktop` | 0,6 MB | |
| `mintsources` | 1,0 MB | |
| `mintupdate` | 4,5 MB | |
| `mintbackup` | 0,4 MB | |
| `mintlocale` | 0,3 MB | |
| `mintnanny` | 0,2 MB | |
| `mintstick` | 0,3 MB | |
| `mintupload` | 0,3 MB | |
| `live-installer` | 19,9 MB | **Trình cài đặt** — sẽ đổi branding thành BytwX |

**Hệ thống lõi & quản lý gói:**

| Repo | Dung lượng | Ghi chú |
|---|---|---|
| `mintsystem` | 0,1 MB | Branding "About" |
| `mintcommon` | 0,4 MB | Thư viện chung của các tool Mint |
| `mintreport` | 2,6 MB | Báo cáo lỗi hệ thống |
| `mintinstall` | 1,2 MB | Software Manager |
| `mintdrivers` | 1,3 MB | Trình quản lý driver |
| `aptkit` | 4,1 MB | Thư viện cài gói qua GUI |
| `repolib` | 0,3 MB | Quản lý repo APT |
| `timeshift` | 6,9 MB | Snapshot hệ thống |
| `mint-translations` | 16,0 MB | Bản dịch — nơi sửa chuỗi thương hiệu tool |

**Thư viện XApp (build-dependency của các tool):**

| Repo | Dung lượng |
|---|---|
| `xapp` | 2,0 MB |
| `python3-xapp` | 0,2 MB |
| `xdg-desktop-portal-xapp` | 0,3 MB |

**Ứng dụng XApp (ship kèm ISO, chỉ patch khi cần rebrand):**

| Repo | Dung lượng | Repo | Dung lượng |
|---|---|---|---|
| `xed` | 19,7 MB | `xviewer` | 9,9 MB |
| `xreader` | 9,3 MB | `pix` | 25,6 MB |
| `warpinator` | 81,9 MB | `sticky` | 1,1 MB |
| `thingy` | 0,3 MB | `webapp-manager` | 5,7 MB |
| `hypnotix` | 1,4 MB | | |

**Tham chiếu CI:** `github-actions` (0,1 MB) — workflow dùng chung của Mint.

*Không vendor: `torvalds/linux` (kernel — quá lớn, không sửa ở giai đoạn này), Calamares (chưa chốt chuyển).*

## Ghi chú nguồn (đã kiểm chứng trong `agents.md`)

## Ghi chú nguồn (đã kiểm chứng trong `agents.md`)

- Công cụ Mint: `github.com/linuxmint/<tên>` — `mintwelcome`, `mintdesktop`, `mintbackup`, `mintlocale`, `mintnanny`, `mintstick`, `mintupload`...
- Thư viện cần khi build: `xapp`, `python3-xapp` (chú ý: repo tên là `python3-xapp`, không phải `python-xapp`).
- Gói nào **không cần sửa code** thì không đưa vào đây — để `BytwX-OS` cài thẳng từ kho APT Ubuntu/Mint.
