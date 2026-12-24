# tests/

Test hành vi (pytest) cho các hàm thuần — chạy không cần GUI:

```bash
python3 -m pytest tests -q
```

Phạm vi hiện tại: `compare_versions` (chống downgrade), `read_pause`/`pause_until`
(đọc chéo 2 format giữa bytwx-update ↔ bytwx-center), `fix_sort_key` (mã bản vá
`BX01.YYYYMMDD.NN` + mã cũ `BX010xx`).

CI chạy bộ test này ở job `lint` (Tools), cùng `bash -n`, `py_compile` và
`shellcheck -S error` (chặn merge).
