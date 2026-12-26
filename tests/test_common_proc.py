# Test bytwx-common — các hàm thuần, không cần GTK/mạng.
import os
import shutil
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bytwx-common"))

from bytwx_common import i18n  # noqa: E402
from bytwx_common import log as clog  # noqa: E402
from bytwx_common import proc  # noqa: E402

posix_only = pytest.mark.skipif(os.name != "posix",
                                reason="pkexec/killpg/start_new_session chỉ có trên POSIX")


# ---------------- i18n ----------------
def test_tr_vi_en():
    assert i18n.tr("ok", "vi") == "Hoàn tất"
    assert i18n.tr("ok", "en") == "Done"


def test_tr_missing_key_returns_key():
    assert i18n.tr("khong-ton-tai", "vi") == "khong-ton-tai"


def test_detect_lang_env(monkeypatch):
    monkeypatch.setenv("BYTWX_LANG", "vi_VN.UTF-8")
    assert i18n.detect_lang() == "vi"
    monkeypatch.setenv("BYTWX_LANG", "en_US.UTF-8")
    assert i18n.detect_lang() == "en"


# ---------------- log.redact ----------------
def test_redact_password_value():
    assert "S3cr3t" not in clog.redact("password=S3cr3t")
    assert "password=***REDACTED***" in clog.redact("password=S3cr3t")


def test_redact_token_and_url():
    out = clog.redact("token=abc123 https://user:hunter2@example.com")
    assert "abc123" not in out and "hunter2" not in out
    assert "https://user:***REDACTED***@example.com" in out


def test_redact_keeps_normal_text():
    assert clog.redact("Cập nhật xong 12 gói") == "Cập nhật xong 12 gói"


def test_redact_authorization_bearer():
    out = clog.redact("Authorization: Bearer abc123.def456")
    assert "abc123" not in out and "def456" not in out
    assert "Authorization" in out and "***REDACTED***" in out


def test_redact_quoted_password_with_spaces():
    out = clog.redact('password="mật khẩu có khoảng trắng"')
    assert "khoảng trắng" not in out


def test_redact_json_style():
    out = clog.redact('{"password": "p@ss w0rd", "user": "bytw"}')
    assert "p@ss w0rd" not in out
    assert '"user": "bytw"' in out  # khóa không nhạy cảm giữ nguyên


def test_redact_cookie_header():
    out = clog.redact("Cookie: session=xyz789; theme=dark")
    assert "xyz789" not in out


# ---------------- proc.run_cmd ----------------
def test_run_cmd_echo():
    rc, out = proc.run_cmd([sys.executable, "-c", "print('bytwx-ok')"], timeout=15)
    assert rc == 0 and "bytwx-ok" in out


def test_run_cmd_timeout_returns_124():
    rc, _ = proc.run_cmd([sys.executable, "-c", "import time; time.sleep(30)"], timeout=1)
    assert rc == 124


def test_run_cmd_missing_binary_returns_127():
    rc, _ = proc.run_cmd(["bytwx-khong-ton-tai-xyz"], timeout=5)
    assert rc == 127


@posix_only
@pytest.mark.skipif(shutil.which("pkexec") is None,
                    reason="runner không có pkexec — đã test riêng nhánh 127")
def test_run_root_script_timeout_and_marker():
    # script in marker rồi treo — timeout phải dừng (124) dù tiến trình im lặng
    script = "echo 'BYTWX-TASK demo rc=0'; sleep 60"
    lines = []
    rc = proc.run_root_script(script, log=lines.append, timeout=2)
    assert rc == 124
    assert any("BYTWX-TASK demo rc=0" in l for l in lines), "marker phải được đọc trước khi timeout"


@posix_only
def test_run_root_script_missing_pkexec_returns_127():
    # LỖI THẬT đã gặp trên CI: FileNotFoundError phải trả 127, không được ném ra ngoài
    if shutil.which("pkexec") is not None:
        pytest.skip("máy có pkexec — không thể giả lập thiếu")
    rc = proc.run_root_script("echo hi", log=None, timeout=5)
    assert rc == 127


# ---------------- pkexec_argv (không có pkexec trên CI => 127 trong ngạch) ----------------
def test_pkexec_argv_missing_returns_127(monkeypatch):
    monkeypatch.setattr(proc.subprocess, "run",
                        lambda *a, **k: (_ for _ in ()).throw(FileNotFoundError()))
    rc, _ = proc.pkexec_argv(["anything"], timeout=5)
    assert rc == 127


@posix_only
def test_run_cmd_timeout_returns_124_posix_real():
    # POSIX thật: xác nhận killpg dọn sạch tiến trình con (không rò rỉ sleep)
    rc, _ = proc.run_cmd(["sleep", "30"], timeout=1)
    assert rc == 124


# ---------------- task.py (Task Runner) ----------------
from bytwx_common.task import TaskRunner  # noqa: E402


def test_task_runner_success_and_progress():
    runner = TaskRunner()
    seen = []

    def work(task):
        task.progress(0.5, "nửa đường")
        seen.append(("ran", task.args["x"]))

    done = []
    t = runner.start("demo.work", work, args={"x": 7},
                     on_progress=lambda t: seen.append(("prog", t.progress_value)),
                     on_finished=lambda t: done.append(t))
    t._thread.join(timeout=10)
    assert t.state == "success" and t.result is None
    assert ("ran", 7) in seen and ("prog", 0.5) in seen
    assert done == [t]


def test_task_runner_failure_sets_state():
    runner = TaskRunner()
    t = runner.start("demo.fail", lambda task: (_ for _ in ()).throw(RuntimeError("boom")))
    t._thread.join(timeout=10)
    assert t.state == "failed" and "boom" in t.error


def test_task_runner_cancel_calls_finished():
    runner = TaskRunner()
    finished = []
    t = runner.start("demo.cancel", lambda task: task.cancel() or "bỏ",
                     on_finished=lambda task: finished.append(task.state))
    t._thread.join(timeout=10)
    assert t.state == "cancelled"
    assert "cancelled" in finished  # on_finished LUÔN được gọi


def test_task_runner_cancel_flag_seen_by_worker():
    import time
    runner = TaskRunner()
    flags = []

    def work(task):
        for _ in range(100):
            if task.is_cancelled():
                flags.append("cancelled-seen")
                return None
            time.sleep(0.01)
        flags.append("not-seen")

    t = runner.start("demo.flag", work)
    t.cancel()
    t._thread.join(timeout=10)
    assert "cancelled-seen" in flags


# ---------------- firstboot 6 bước (kiểm tra cấu trúc bằng đọc source) ----------------
def test_firstboot_six_steps():
    src = open(os.path.join(os.path.dirname(__file__), "..", "bytwx-firstboot", "bytwx-firstboot"),
               encoding="utf-8").read()
    for name in ("_page_language", "_page_mode", "_page_taskbar", "_page_apps",
                 "_page_safety", "_page_finish"):
        assert f"def {name}" in src, f"thiếu {name}"
    assert "1/6" in src and "6/6" in src
    assert 'results["mode"]' in src and "rb_mode_dark" in src
    assert "BYTWX-TASK" in src


def test_firstboot_no_orphan_widgets():
    # Các widget chk_* đọc trong start() phải được tạo trong một trang nào đó
    src = open(os.path.join(os.path.dirname(__file__), "..", "bytwx-firstboot", "bytwx-firstboot"),
               encoding="utf-8").read()
    for w in ("chk_power", "chk_nobt", "chk_drivers", "chk_ufw", "chk_clam",
              "chk_snapshot", "chk_vi", "chk_codecs", "chk_browser", "cb_bundle",
              "cb_layout", "cb_effects", "rb_mode_dark", "chk_picom"):
        assert f"self.{w} =" in src, f"thiếu widget {w}"
    # _page_hardware đã xóa (tách vào mode/taskbar/apps/safety)
    assert "def _page_hardware" not in src


def test_task_runner_nonzero_return_is_failed():
    runner = TaskRunner()
    t = runner.start("demo.rc", lambda task: 1)
    t._thread.join(timeout=10)
    assert t.state == "failed" and "Mã thoát 1" in (t.error or "")


def test_task_runner_zero_return_is_success():
    runner = TaskRunner()
    t = runner.start("demo.ok", lambda task: 0)
    t._thread.join(timeout=10)
    assert t.state == "success"
