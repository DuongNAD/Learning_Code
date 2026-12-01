"""Bài tập Module 3: pandas.

Dữ liệu: data/don_hang.csv, data/khach_hang.csv
(tự soạn, mô phỏng; đơn giá: nghìn đồng).
Chạy: python -m pytest test_m3_exercises.py
"""
import pandas as pd


def them_doanh_thu(bang):
    """Bài 1. Bản sao có thêm cột
    doanh_thu = so_luong * don_gia.
    Không sửa bảng gốc: bang.copy().
    """
    # TODO
    raise NotImplementedError


def loc_danh_muc(bang, ten):
    """Bài 2. Các hàng có danh_muc == ten."""
    # TODO: lọc bằng điều kiện
    raise NotImplementedError


def ti_le_thieu(bang):
    """Bài 3. Tỉ lệ ô trống mỗi cột,
    là Series số thực từ 0 đến 1.
    """
    # TODO: isna() rồi mean()
    raise NotImplementedError


def dt_theo_danh_muc(bang):
    """Bài 4. Tổng doanh_thu mỗi
    danh_muc, giảm dần. bang đã có
    cột doanh_thu (bài 1).
    """
    # TODO: groupby, sum, sort_values
    raise NotImplementedError


def dt_theo_thanh_pho(don, kh):
    """Bài 5. Tổng doanh thu mỗi
    thanh_pho, giảm dần. Chỉ giữ
    đơn có khách trong kh.
    """
    # TODO: merge, doanh thu, groupby
    raise NotImplementedError
