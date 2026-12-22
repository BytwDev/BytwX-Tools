# BytwX-Tools

> Mã nguồn công cụ riêng của Bytw và các công cụ Mint đã sửa. Repo này **chỉ chứa mã nguồn** — đóng gói `.deb` và CI build nằm ở `BytwX-Packages`.

## Cấu trúc (sẽ lớn dần theo lộ trình)

```text
BytwX-Tools/
├── mintwelcome/     # công cụ đầu tiên được sửa (màn hình chào mừng — dễ thấy, dễ test)
└── <tool-khác>/     # mintdesktop, mintsources, mintupdate... khi có nhu cầu
```

## Quy tắc làm việc

1. **Clone gốc tham chiếu** vào `vendor/` (gitignored): `git clone --depth 1 https://github.com/linuxmint/mintwelcome.git vendor/mintwelcome`
2. Copy mã nguồn gốc ra thư mục tool (`mintwelcome/`), rồi sửa trên bản copy đó — vendor giữ làm bản đối chiếu khi upstream cập nhật.
3. Khi sửa xong: tạo/ cập nhật gói trong `BytwX-Packages/packages/<tên-tool>/debian/` → CI tự build `.deb` → đẩy lên Releases → `BytwX-OS` nạp vào khi build ISO.

## Repo Mint gốc đã tải về `vendor/` (cục bộ, gitignored)

| Repo | Dung lượng | Ghi chú |
|---|---|---|
| `mintwelcome` | 0,3 MB | Công cụ đầu tiên sẽ sửa |
| `mintdesktop` | 0,6 MB | |
| `mintsources` | 1,0 MB | |
| `mintupdate` | 4,5 MB | |
| `mintbackup` | 0,4 MB | Còn lại: tải thêm khi có nhu cầu sửa |
| `mintlocale` | 0,3 MB | |
| `mintnanny` | 0,2 MB | |
| `mintstick` | 0,3 MB | |
| `mintupload` | 0,3 MB | |

## Ghi chú nguồn (đã kiểm chứng trong `agents.md`)

- Công cụ Mint: `github.com/linuxmint/<tên>` — `mintwelcome`, `mintdesktop`, `mintbackup`, `mintlocale`, `mintnanny`, `mintstick`, `mintupload`...
- Thư viện cần khi build: `xapp`, `python3-xapp` (chú ý: repo tên là `python3-xapp`, không phải `python-xapp`).
- Gói nào **không cần sửa code** thì không đưa vào đây — để `BytwX-OS` cài thẳng từ kho APT Ubuntu/Mint.
