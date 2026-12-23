"""Test Module 8. Chạy: python -m pytest test_m8_exercises.py

Các số mong đợi của Bài 3, 4, 5 là kết quả chạy thật trên
data/nha_dat.csv (mô phỏng). Sai khác rất nhỏ được bỏ qua.
"""
from pathlib import Path

import pandas as pd
import pytest

import m8_exercises as ex

DATA = Path(__file__).parent / "data"


def gan(x):
    return pytest.approx(x, rel=1e-3)


@pytest.fixture
def bang():
    return pd.read_csv(DATA / "nha_dat.csv")


def test_bai1_do_sai_so():
    kq = ex.do_sai_so([100, 200, 300, 400], [90, 230, 300, 360])
    assert kq["sai_so"] == [10, 30, 0, 40], "sai số không được âm"
    assert kq["mae"] == gan(20)
    assert ex.do_sai_so([5], [1])["mae"] == gan(4)


def test_bai2_chon_duong():
    xs = [1, 2, 4, 5]
    ys = [12, 19, 41, 50]
    duong = [{"a": 8, "b": 2}, {"a": 10, "b": 0},
             {"a": 9, "b": 4}]
    assert ex.chon_duong(duong, xs, ys) == {
        "a": 10, "b": 0, "mae": gan(1.0)}
    # đường tốt nhất nằm ở đầu danh sách
    assert ex.chon_duong(duong[::-1], xs, ys)["a"] == 10
    assert ex.chon_duong(duong[:1], xs, ys)["a"] == 8


def test_bai3_du_doan_mot_nha(bang):
    assert ex.du_doan_mot_nha(bang, "dien_tich", 100) == gan(3631.87)
    assert ex.du_doan_mot_nha(bang, "cach_trung_tam", 5) == \
        gan(2911.55)


def test_bai4_loi_train_test(bang):
    kq = ex.loi_train_test(bang, ["dien_tich"], 0)
    assert kq["train"] == gan(346.35), "fit trên train thôi"
    assert kq["test"] == gan(394.84)
    kq = ex.loi_train_test(bang, ["dien_tich", "cach_trung_tam"], 7)
    assert kq["train"] == gan(353.71)
    assert kq["test"] == gan(289.98)


def test_bai5_so_voi_baseline(bang):
    kq = ex.so_voi_baseline(bang, ["dien_tich"], 0)
    assert kq["baseline"] == gan(711.17), "lấy trung bình của train"
    assert kq["mo_hinh"] == gan(394.84)
    assert kq["tot_hon"] is True
    kq = ex.so_voi_baseline(bang, ["tuoi_nha"], 7)
    assert kq["baseline"] == gan(646.64)
    assert kq["mo_hinh"] == gan(655.71)
    assert kq["tot_hon"] is False, "không phải lúc nào cũng hơn"
