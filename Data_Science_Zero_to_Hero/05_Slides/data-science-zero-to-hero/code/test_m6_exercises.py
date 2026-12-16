"""Test Module 6. Chạy: python -m pytest test_m6_exercises.py

Mỗi test chạy câu SQL của bạn trên SQLite, rồi so với
cùng câu hỏi làm bằng pandas.
"""
from pathlib import Path

import pandas as pd
import pytest

import m6_exercises as ex
from m6_examples import hoi, tao_csdl

DATA = Path(__file__).parent / "data"


@pytest.fixture(scope="module")
def conn():
    return tao_csdl()


@pytest.fixture
def don():
    df = pd.read_csv(DATA / "don_hang.csv")
    df["doanh_thu"] = df["so_luong"] * df["don_gia"]
    return df


@pytest.fixture
def kh():
    return pd.read_csv(DATA / "khach_hang.csv")


def dung_cot(kq, cot):
    assert list(kq.columns) == cot, f"Cần đúng các cột {cot}"


def test_bai1_dien_tu(conn, don):
    kq = hoi(conn, ex.bai1_sql())
    dung_cot(kq, ["ma_don", "san_pham", "so_luong"])
    mong = don[don["danh_muc"] == "Điện tử"].sort_values("ma_don")
    assert kq["ma_don"].tolist() == mong["ma_don"].tolist()
    assert kq["so_luong"].tolist() == mong["so_luong"].tolist()


def test_bai2_thieu(conn, don):
    kq = hoi(conn, ex.bai2_sql())
    dung_cot(kq, ["ma_don"])
    thieu = don["so_luong"].isna() | don["don_gia"].isna()
    assert kq["ma_don"].tolist() == don[thieu]["ma_don"].tolist()
    assert kq["ma_don"].tolist() == ["D06", "D11"]


def test_bai3_dt_danh_muc(conn, don):
    kq = hoi(conn, ex.bai3_sql())
    dung_cot(kq, ["danh_muc", "doanh_thu"])
    mong = don.groupby("danh_muc")["doanh_thu"].sum()
    mong = mong.sort_values(ascending=False)
    assert kq["danh_muc"].tolist() == mong.index.tolist()
    assert kq["doanh_thu"].tolist() == pytest.approx(mong.tolist())


def test_bai4_khach_lon(conn, don):
    kq = hoi(conn, ex.bai4_sql())
    dung_cot(kq, ["ma_kh", "doanh_thu"])
    tong = don.groupby("ma_kh")["doanh_thu"].sum()
    mong = tong[tong >= 500].sort_values(ascending=False)
    assert kq["ma_kh"].tolist() == mong.index.tolist()
    assert kq["doanh_thu"].tolist() == pytest.approx(mong.tolist())


def test_bai5_thanh_pho(conn, don, kh):
    kq = hoi(conn, ex.bai5_sql())
    dung_cot(kq, ["thanh_pho", "doanh_thu"])
    gop = don.merge(kh, on="ma_kh", how="inner")
    mong = gop.groupby("thanh_pho")["doanh_thu"].sum()
    mong = mong.sort_values(ascending=False)
    assert kq["thanh_pho"].tolist() == mong.index.tolist()
    assert kq["doanh_thu"].tolist() == pytest.approx(mong.tolist())
