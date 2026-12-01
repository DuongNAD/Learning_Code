"""Test cho bài tập Module 1. Chạy: python -m pytest test_m1_exercises.py"""
from m1_exercises import (dem_dat, dem_tan_suat, loc_san_pham,
                          phan_loai_nhiet_do, trung_binh)


def test_bai1_dem_dat():
    assert dem_dat([4, 5, 9]) == 2
    assert dem_dat([]) == 0
    assert dem_dat([1, 2, 3], nguong=2) == 2


def test_bai2_trung_binh():
    assert trung_binh([2, 4, 9]) == 5.0
    assert trung_binh([7]) == 7.0
    assert trung_binh([]) == 0.0
    assert isinstance(trung_binh([1, 2]), float)


def test_bai3_phan_loai_nhiet_do():
    assert phan_loai_nhiet_do(10) == "Lạnh"
    assert phan_loai_nhiet_do(15) == "Mát"
    assert phan_loai_nhiet_do(24.9) == "Mát"
    assert phan_loai_nhiet_do(25) == "Nóng"


def test_bai4_dem_tan_suat():
    assert dem_tan_suat(["a", "b", "a"]) == {"a": 2, "b": 1}
    assert dem_tan_suat([]) == {}


def test_bai5_loc_san_pham():
    sp = [{"ten": "But", "gia": 5}, {"ten": "Vo", "gia": 12},
          {"ten": "Thuoc", "gia": 10}]
    assert loc_san_pham(sp, 10) == ["But", "Thuoc"]
    assert loc_san_pham(sp, 1) == []
