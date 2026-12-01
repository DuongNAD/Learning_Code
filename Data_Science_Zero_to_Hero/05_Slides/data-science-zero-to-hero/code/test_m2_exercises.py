"""Test Module 2. Chạy: python -m pytest test_m2_exercises.py"""
import inspect

import numpy as np

import m2_exercises as ex


def _khong_co_vong_for(ham):
    src = inspect.getsource(ham)
    assert "for " not in src and "while " not in src


def test_bai1_c_sang_f():
    kq = ex.c_sang_f(np.array([0.0, 100.0, -40.0]))
    assert np.allclose(kq, [32.0, 212.0, -40.0])
    _khong_co_vong_for(ex.c_sang_f)


def test_bai2_ngay_nong():
    kq = ex.ngay_nong(np.array([28, 31, 30, 35]))
    assert kq.tolist() == [31, 30, 35]
    assert ex.ngay_nong(np.array([20, 25]), nguong=25).tolist() == [25]
    _khong_co_vong_for(ex.ngay_nong)


def test_bai3_so_ngay_nong():
    assert ex.so_ngay_nong(np.array([28, 31, 30])) == 2
    assert ex.so_ngay_nong(np.array([10, 12])) == 0
    assert isinstance(ex.so_ngay_nong(np.array([31])), int)
    _khong_co_vong_for(ex.so_ngay_nong)


def test_bai4_tb_theo_tuan():
    bang = np.array([list(range(7)), [10] * 7])
    assert np.allclose(ex.tb_theo_tuan(bang), [3.0, 10.0])
    _khong_co_vong_for(ex.tb_theo_tuan)


def test_bai5_chuan_hoa():
    kq = ex.chuan_hoa(np.array([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]))
    assert np.isclose(kq.mean(), 0.0)
    assert np.isclose(kq.std(), 1.0)
    _khong_co_vong_for(ex.chuan_hoa)
