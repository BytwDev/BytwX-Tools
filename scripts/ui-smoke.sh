#!/usr/bin/env bash
# UI smoke test cho các app GTK của BytwX — chạy trong Xvfb (không cần ISO/QEMU).
#   Cách gọi (script KHÔNG tự khởi động X; wrapper chịu trách nhiệm):
#     xvfb-run -a -s "-screen 0 1366x768x24" dbus-run-session -- bash scripts/ui-smoke.sh 1366x768
#   Với mỗi app × mode (light/dark): chạy app, chờ vẽ, kiểm tra còn sống,
#   quét log lỗi (Traceback/Import/CssProvider/CRITICAL…), chụp màn hình, đóng gọn.
#   Kết quả: artifacts/ui-smoke/<app>-<mode>-<res>.log|png + summary.md
#   Exit code: 0 khi mọi app PASS; 1 khi có app crash / lỗi import / lỗi CSS.
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${UI_SMOKE_OUT:-$ROOT/artifacts/ui-smoke}"
SHOT_WAIT="${UI_SMOKE_WAIT:-4}"          # giây chờ cửa sổ vẽ xong
RES="${1:-1366x768}"

# App → đường dẫn trong repo (bytwx-security nằm ở security/)
declare -A APP_PATH=(
  [bytwx-center]="bytwx-center/bytwx-center"
  [bytwx-security]="security/bytwx-security"
  [bytwx-update]="bytwx-update/bytwx-update"
  [bytwx-firstboot]="bytwx-firstboot/bytwx-firstboot"
)
APPS=(bytwx-center bytwx-security bytwx-update bytwx-firstboot)
declare -A MODE_THEME=([light]="Fluent-Light" [dark]="Fluent-Dark")
MODES=(light dark)
# Mẫu lỗi: traceback/import/CSS/Critical + thông điệp crash tự viết của app
# (center/update/firstboot bắt Exception ở main() rồi in "Không mở được …: <lỗi>")
ERR_RE='traceback|syntaxerror|modulenotfounderror|importerror|cssprovider|critical|theme parsing|không mở được|could not open display'

FAILS=0
declare -a SUMMARY_ROWS=()

log() { printf '[ui-smoke] %s\n' "$*"; }
fail() { printf '[ui-smoke][FAIL] %s\n' "$*" >&2; }

# ------------------------------------------------------------------ tiền kiểm
if [[ ! "$RES" =~ ^[0-9]+x[0-9]+$ ]]; then
  fail "Độ phân giải không hợp lệ: '$RES' (dạng WxH, ví dụ 1366x768)"; exit 2
fi
if [[ -z "${DISPLAY:-}" ]]; then
  fail "Không có DISPLAY — hãy gọi qua: xvfb-run -a -s \"-screen 0 ${RES}x24\" dbus-run-session -- bash $0 $RES"
  exit 2
fi
if ! command -v xdpyinfo >/dev/null 2>&1 || ! xdpyinfo >/dev/null 2>&1; then
  fail "X server trên DISPLAY=${DISPLAY:-} không trả lời (x11-utils cài chưa?)"; exit 2
fi
command -v scrot >/dev/null 2>&1 || command -v import >/dev/null 2>&1 \
  || { fail "Thiếu scrot và import (imagemagick) — không chụp được màn hình"; exit 2; }

mkdir -p "$OUT"
export OPENBLAS_VERBOSE=0
export GDK_BACKEND=x11
export NO_COLOR=1
export PYTHONPATH="$ROOT/bytwx-common${PYTHONPATH:+:$PYTHONPATH}"
export LC_ALL=C.UTF-8

# WM nền để cửa sổ có khung/tiêu đề thật (thiếu openbox thì vẫn chạy, chỉ thiếu viền)
WM_PID=""
if command -v openbox >/dev/null 2>&1; then
  openbox >/dev/null 2>&1 & WM_PID=$!
  log "openbox chạy nền (pid $WM_PID)"
else
  log "[CẢNH BÁO] thiếu openbox — chụp vẫn thực hiện nhưng không có WM"
fi

first_error_line() {  # file -> dòng lỗi đầu tiên khớp ERR_RE (không phân biệt hoa-thường)
  grep -Ein "$ERR_RE" "$1" 2>/dev/null | head -n1 | cut -c1-200
}

shot() {  # đường-đích-ảnh
  local png="$1"
  rm -f "$png"
  if command -v scrot >/dev/null 2>&1; then scrot -o "$png" 2>/dev/null; fi
  if [[ ! -s "$png" ]] && command -v import >/dev/null 2>&1; then
    import -window root "$png" 2>/dev/null || true
  fi
  [[ -s "$png" ]]
}

stop_group() {  # pid leader của process group (đã setsid)
  local pid="$1"
  kill -TERM -- "-$pid" 2>/dev/null || kill -TERM "$pid" 2>/dev/null || true
  for _ in 1 2 3 4 5 6 7 8 9 10; do
    kill -0 -- "-$pid" 2>/dev/null || kill -0 "$pid" 2>/dev/null || return 0
    sleep 0.3
  done
  kill -KILL -- "-$pid" 2>/dev/null || kill -KILL "$pid" 2>/dev/null || true
  wait "$pid" 2>/dev/null || true
}

for app in "${APPS[@]}"; do
  src="$ROOT/${APP_PATH[$app]:-}"
  if [[ -z "$src" || ! -f "$src" ]]; then
    fail "$app: không tìm thấy $src"
    SUMMARY_ROWS+=("| \`$app\` | (mọi mode) | $RES | FAIL | không tìm thấy file app |")
    FAILS=$((FAILS + 1))
    continue
  fi
  for mode in "${MODES[@]}"; do
    base="${app}-${mode}-${RES}"
    logfile="$OUT/${base}.log"
    pngfile="$OUT/${base}.png"
    : >"$logfile"
    log "Chạy $app [$mode @ $RES] …"

    # setsid: tạo process group riêng — đóng gọn bằng kill cả nhóm, không dính app con
    setsid env GTK_THEME="${MODE_THEME[$mode]}" \
      "$src" >>"$logfile" 2>&1 &
    pid=$!

    sleep "$SHOT_WAIT"
    if kill -0 "$pid" 2>/dev/null; then alive=1; else alive=0; fi

    shot "$pngfile" || log "[CẢNH BÁO] không chụp được ảnh cho $base"

    errline="$(first_error_line "$logfile")"
    tail_ctx="$(tail -n 4 "$logfile" 2>/dev/null | cut -c1-200 | tr '\n' ' ¦ ')"
    tail_ctx="${tail_ctx//|/\\|}"
    errline="${errline//|/\\|}"
    status=PASS; reason=""
    if [[ "$alive" != 1 ]]; then status=FAIL; reason="app thoát ngay trong ${SHOT_WAIT}s"; fi
    if [[ -n "$errline" ]]; then
      status=FAIL
      reason="${reason:+$reason; }log có lỗi: $errline"
    fi
    if [[ "$status" == "FAIL" ]]; then
      FAILS=$((FAILS + 1))
      # Annotation hiện trực tiếp trên GitHub UI + đọc được qua API công khai
      # (kèm 4 dòng cuối log để nhìn thấy nguyên nhân thật không cần tải artifact)
      printf '::error title=UI smoke: %s [%s @ %s]::%s — log: %s\n' \
        "$app" "$mode" "$RES" "${reason:-không rõ}" "${tail_ctx:-<log trống>}"
    fi

    SUMMARY_ROWS+=("| \`$app\` | $mode | $RES | $status | ${reason:-—} |")
    log "$app [$mode @ $RES]: $status ${reason:+— $reason}"
    stop_group "$pid"
  done
done

[[ -n "$WM_PID" ]] && { kill "$WM_PID" 2>/dev/null || true; wait "$WM_PID" 2>/dev/null || true; }

# ------------------------------------------------------------------ summary.md
{
  echo "# BytwX UI smoke — $RES"
  echo
  echo "| App | Mode | Độ phân giải | Kết quả | Lý do / dòng lỗi đầu tiên |"
  echo "|---|---|---|---|---|"
  for r in "${SUMMARY_ROWS[@]}"; do echo "$r"; done
  echo
  if [[ "$FAILS" -eq 0 ]]; then
    echo "**Kết quả: ${#SUMMARY_ROWS[@]}/${#SUMMARY_ROWS[@]} PASS** ✅"
  else
    echo "**Kết quả: $FAILS/${#SUMMARY_ROWS[@]} FAIL** ❌"
  fi
} >"$OUT/summary.md"

cat "$OUT/summary.md"
if [[ "$FAILS" -gt 0 ]]; then
  fail "$FAILS kiểm thử FAIL — xem artifacts/ui-smoke/"
  exit 1
fi
log "Tất cả PASS (${#SUMMARY_ROWS[@]} kiểm thử)"
exit 0
