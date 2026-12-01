"""Test Module 3. Chạy: python -m pytest test_m3_exercises.py"""
from pathlib import Path

import pandas as pd
import pytest

import m3_exercises as ex

DATA = Path(__file__).parent / "data"


@pytest.fixture
def don():
    return pd.read_csv(DATA / "don_hang.csv")


@pytest.fixture
def kh():
    return pd.read_csv(DATA / "khach_hang.csv")


def test_bai1_them_doanh_thu(don):
    kq = ex.them_doanh_thu(don)
    assert "doanh_thu" not in don.columns
    assert kq.loc[0, "doanh_thu"] == 50
    assert kq["doanh_thu"].isna().sum() == 2
    assert len(kq) == len(don)


def test_bai2_loc_danh_muc(don):
    kq = ex.loc_danh_muc(don, "Điện tử")
    assert len(kq) == 6
    assert set(kq["danh_muc"]) == {"Điện tử"}
    assert len(ex.loc_danh_muc(don, "Sách")) == 0


def test_bai3_ti_le_thieu(don):
    kq = ex.ti_le_thieu(don)
    assert kq["so_luong"] == pytest.approx(1 / 16)
    assert kq["ma_don"] == 0
    assert len(kq) == len(don.columns)


def test_bai4_dt_theo_danh_muc(don):
    don = don.assign(doanh_thu=don["so_luong"] * don["don_gia"])
    kq = ex.dt_theo_danh_muc(don)
    assert kq.index[0] == "Điện tử"
    assert kq["Điện tử"] == pytest.approx(2800)
    assert list(kq) == sorted(kq, reverse=True)


def test_bai5_dt_theo_thanh_pho(don, kh):
    kq = ex.dt_theo_thanh_pho(don, kh)
    assert kq.index[0] == "Hà Nội"
    assert "Huế" not in kq.index
    assert kq.sum() == pytest.approx(4674)
    assert list(kq) == sorted(kq, reverse=True)
