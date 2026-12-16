"""Test Module 5. Chạy: python -m pytest test_m5_exercises.py"""
import inspect
import math
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

import m5_exercises as ex

DATA = Path(__file__).parent / "data"


@pytest.fixture
def bang():
    df = pd.read_csv(DATA / "ban_hang.csv")
    df["doanh_thu"] = df["so_luong"] * df["don_gia"]
    return df


def test_bai1_do_lech_chuan_mau():
    assert ex.do_lech_chuan_mau([2, 4, 4, 4, 5, 5, 7, 9]) == \
        pytest.approx(2.1380899)
    assert ex.do_lech_chuan_mau([1, 1, 1]) == 0
    ds = [3.5, 7.0, 1.25, 9.0, 4.0]
    assert ex.do_lech_chuan_mau(ds) == pytest.approx(np.std(ds, ddof=1))
    nguon = inspect.getsource(ex.do_lech_chuan_mau)
    code = nguon.split('"""')[2]  # bỏ docstring
    for cam in ("np.std", "np.var", ".std(", ".var(", "statistics"):
        assert cam not in code, f"Bài 1 cần tính tay, không dùng {cam}"


def test_bai2_tom_tat(bang):
    kq = ex.tom_tat(pd.Series([1, 2, 3, 10]))
    assert set(kq) == {"trung_binh", "trung_vi", "do_lech_chuan"}
    assert kq["trung_binh"] == pytest.approx(4.0)
    assert kq["trung_vi"] == pytest.approx(2.5)
    assert kq["do_lech_chuan"] == pytest.approx(math.sqrt(50 / 3))
    kq = ex.tom_tat(bang["doanh_thu"])
    assert kq["trung_binh"] == pytest.approx(580.925, abs=0.01)
    assert kq["trung_vi"] == pytest.approx(450.0)
    assert kq["do_lech_chuan"] == pytest.approx(547.04, abs=0.01), \
        "Độ lệch chuẩn dùng ddof=1"


def test_bai3_ktc_danh_muc(bang):
    thap, cao = ex.ktc_danh_muc(bang, "Điện tử")
    assert thap == pytest.approx(786.76, abs=0.01)
    assert cao == pytest.approx(929.56, abs=0.01)
    thap, cao = ex.ktc_danh_muc(bang, "Sách")
    assert thap < 337.78 < cao, "Trung bình mẫu nằm giữa khoảng"


def test_bai4_ti_le_chua():
    kq = ex.ti_le_chua(1000, 50, 0)
    assert 0 <= kq <= 1, "Tỉ lệ phải từ 0 đến 1"
    assert 0.92 <= kq <= 0.97, \
        "Khoảng 95% nên chứa trung bình thật khoảng 95% số lần"
    kq10 = ex.ti_le_chua(10, 50, 1)
    assert round(kq10 * 10, 9) == round(kq10 * 10), \
        "10 lần lặp thì tỉ lệ là bội của 0,1"


def test_bai5_kiem_dinh_sale(bang):
    chenh, p = ex.kiem_dinh_sale(bang)
    assert chenh == pytest.approx(78.32, abs=0.01), \
        "Nhóm sale (tháng 11, 12) trừ nhóm còn lại"
    assert 0.08 <= p <= 0.17
