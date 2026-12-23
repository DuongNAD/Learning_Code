"""Test Module 11. Chạy: python -m pytest test_m11_exercises.py"""
import pytest

import m11_exercises as ex


def test_bai1_xa_nhat():
    diem = [[0, 0], [1, 1], [-6, 0], [3, 4]]
    assert ex.diem_xa_tam_nhat(diem, [0, 0]) == 2


def test_bai1_tam_khac_goc():
    assert ex.diem_xa_tam_nhat([[9, 9], [0, 0], [8, 8]], [9, 8]) == 1


def test_bai2_inertia():
    diem = [[1, 1], [3, 1], [10, 10], [10, 14]]
    ket = ex.tinh_inertia(diem, [1, 1, 0, 0], [[10, 12], [2, 1]])
    assert ket == pytest.approx(10), "kiểm tâm của từng điểm, không lấy căn"


def test_bai2_trung_tam():
    assert ex.tinh_inertia([[2, 3]], [0], [[2, 3]]) == 0


def test_bai3_dem():
    assert ex.dem_theo_cum([2, 2, 0, 2]) == {2: 3, 0: 1}


def test_bai3_rong():
    assert ex.dem_theo_cum([]) == {}


def test_bai4_loc():
    khach = [
        {"ma_kh": "K1", "so_ngay": 60, "tong_tien": 300},
        {"ma_kh": "K2", "so_ngay": 59, "tong_tien": 900},
        {"ma_kh": "K3", "so_ngay": 100, "tong_tien": 299},
        {"ma_kh": "K4", "so_ngay": 61, "tong_tien": 1000},
    ]
    assert ex.khach_can_goi_lai(khach, 60, 300) == ["K1", "K4"], \
        "xem lại: từ ... trở lên, và cần cả hai điều kiện"


def test_bai5_gay_khuyu():
    assert ex.chon_so_cum([1000, 600, 200, 180, 170], 0.2) == 3


def test_bai5_khong_gay():
    assert ex.chon_so_cum([100, 50, 20], 0.2) == 3


def test_bai5_ngay_dau():
    assert ex.chon_so_cum([100, 95, 10], 0.2) == 1
