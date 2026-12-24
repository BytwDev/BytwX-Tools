# -*- coding: utf-8 -*-
"""Test hành vi các hàm thuần của BytwX Tools (chạy không cần GUI).

Chạy: python3 -m pytest tests -q
Môi trường Linux có dpkg (Ubuntu runner) — không cần gi, GTK hay quyền root.
"""
import importlib.machinery
import importlib.util
import io
import os
import shutil
import sys
import tempfile
import time
import types

import pytest

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

_requires_dpkg = pytest.mark.skipif(shutil.which("dpkg") is None, reason="cần dpkg")


class _GuiMeta(type):
    def __getattr__(cls, name):
        return _GuiStub


class _GuiStub(metaclass=_GuiMeta):
    """Chỏm GUI: dùng làm lớp cha khi import; tạo thực thể sẽ báo lỗi."""

    def __init__(self, *a, **k):
        raise RuntimeError("GUI không khả dụng trong test")


class _RepoModule(types.ModuleType):
    def __getattr__(self, name):
        return _GuiStub


def _stub_gi():
    """Cho phép import module GUI mà không cài PyGObject: thay gi bằng stub."""
    if "gi" in sys.modules:
        return
    gi = types.ModuleType("gi")
    gi.require_version = lambda *a, **k: None
    repo = _RepoModule("gi.repository")
    gi.repository = repo
    sys.modules["gi"] = gi
    sys.modules["gi.repository"] = repo


def _load(path, name):
    _stub_gi()
    # file script không có đuôi .py — phải truyền loader tường minh
    loader = importlib.machinery.SourceFileLoader(name, path)
    spec = importlib.util.spec_from_file_location(name, path, loader=loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def upd():
    return _load(os.path.join(TOOLS, "bytwx-update", "bytwx-update"), "bytwx_update_test")


def _center(tag):
    return _load(os.path.join(TOOLS, "bytwx-center", "bytwx-center"), "bytwx_center_test_" + tag)


# ---------------------------------------------------------------- compare_versions
@_requires_dpkg
def test_compare_versions_newer(upd):
    assert upd.compare_versions("1.2", "1.3") is True


@_requires_dpkg
def test_compare_versions_equal(upd):
    assert upd.compare_versions("1.3", "1.3") is False


@_requires_dpkg
def test_compare_versions_blocks_downgrade(upd):
    # remote cũ hơn local => KHÔNG cài (chống downgrade)
    assert upd.compare_versions("1.3", "1.2") is False


@_requires_dpkg
def test_compare_versions_unparseable_skips(upd):
    # không so sánh được (định dạng lạ) => bỏ qua, không đoán
    assert upd.compare_versions("bản-đặc-biệt", "1.3") is False


@_requires_dpkg
def test_compare_versions_empty(upd):
    assert upd.compare_versions("", "1.0") is True
    assert upd.compare_versions("1.0", "") is False


# ---------------------------------------------------------------- pause: 2 chiều
def test_pause_write_then_read_epoch(upd, tmp_path):
    upd.PAUSE_FILE = str(tmp_path / "paused-until")
    upd.STATE_DIR = str(tmp_path)
    upd.set_pause(7)
    active, desc = upd.read_pause()
    assert active is True
    assert "7" in desc


def test_pause_read_epoch_file_from_settings(upd, tmp_path):
    # bytwx-center ghi epoch (giây) — updater phải đọc được
    upd.PAUSE_FILE = str(tmp_path / "paused-until")
    with io.open(upd.PAUSE_FILE, "w", encoding="utf-8") as fh:
        fh.write(str(int(time.time() + 7 * 86400)))
    active, _ = upd.read_pause()
    assert active is True


def test_pause_read_isoformat_from_center(upd, tmp_path):
    # bản center cũ ghi ISO date — updater vẫn đọc được, không crash
    import datetime
    upd.PAUSE_FILE = str(tmp_path / "paused-until")
    future = (datetime.datetime.now() + datetime.timedelta(days=7)).isoformat()
    with io.open(upd.PAUSE_FILE, "w", encoding="utf-8") as fh:
        fh.write(future)
    active, _ = upd.read_pause()
    assert active is True


def test_pause_garbage_is_not_active(upd, tmp_path):
    upd.PAUSE_FILE = str(tmp_path / "paused-until")
    with io.open(upd.PAUSE_FILE, "w", encoding="utf-8") as fh:
        fh.write("không-phải-thời-gian")
    active, _ = upd.read_pause()
    assert active is False


# ---------------------------------------------------------------- mã bản vá BX01.YYYYMMDD.NN
def test_fix_key_new_and_legacy(upd):
    fix_key = upd.fix_sort_key
    new_id = fix_key("BX01.20261224.03")
    legacy_id = fix_key("BX01003")
    assert new_id[0] == "01" and new_id[1] == "20261224" and new_id[2] == 3
    assert legacy_id[0] == "01" and legacy_id[2] == 3  # mã cũ vẫn đọc được


def test_fix_key_sort_order(upd):
    fix_key = upd.fix_sort_key
    ids = ["BX01.20261225.01", "BX01003", "BX01.20261224.02", "BX01.20261224.01"]
    ordered = sorted(ids, key=fix_key)
    # mã cũ trước, bản mới xếp theo ngày rồi STT
    assert ordered.index("BX01003") < ordered.index("BX01.20261224.01")
    assert ordered.index("BX01.20261224.01") < ordered.index("BX01.20261224.02")
    assert ordered.index("BX01.20261224.02") < ordered.index("BX01.20261225.01")
    fix_key("rác-vô-định")  # không raise


# ---------------------------------------------------------------- center: pause_until đọc 2 format
def test_center_pause_until_reads_epoch():
    center = _center("epoch")
    with tempfile.TemporaryDirectory() as d:
        center.PAUSE_FILE = os.path.join(d, "paused-until")
        with io.open(center.PAUSE_FILE, "w", encoding="utf-8") as fh:
            fh.write(str(int(time.time() + 60)))
        assert int(float(center.pause_until())) > int(time.time())


def test_center_pause_until_reads_isoformat():
    import datetime
    center = _center("iso")
    with tempfile.TemporaryDirectory() as d:
        center.PAUSE_FILE = os.path.join(d, "paused-until")
        with io.open(center.PAUSE_FILE, "w", encoding="utf-8") as fh:
            fh.write((datetime.datetime.now() + datetime.timedelta(days=7)).isoformat())
        assert center.pause_until() != ""


def test_center_pause_until_garbage_empty():
    center = _center("garbage")
    with tempfile.TemporaryDirectory() as d:
        center.PAUSE_FILE = os.path.join(d, "paused-until")
        with io.open(center.PAUSE_FILE, "w", encoding="utf-8") as fh:
            fh.write("rác")
        assert center.pause_until() == ""
