"""Test mẫu cho Bài 1.6: một test CỐ Ý báo FAILED."""
from vi_du_test import gia_sau_giam, tong_tien


def test_gia_sau_giam():
    assert gia_sau_giam(30, 5) == 25


def test_tong_tien():
    assert tong_tien([3, 2]) == 5
