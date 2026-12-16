"""Bài tập Module 3: pandas.

Dữ liệu: data/don_hang.csv, data/khach_hang.csv
(tự soạn, mô phỏng; đơn giá: nghìn đồng).
Chạy test: python -m pytest test_m3_exercises.py
Chạy thử trên dữ liệu thật: python m3_exercises.py
"""
from pathlib import Path
from turtledemo import peace

import pandas as pd

def them_doanh_thu(bang):
    """Bài 1. Bản sao có thêm cột
    doanh_thu = so_luong * don_gia.
    Không sửa bảng gốc: bang.copy().
    """
    # TODO
    df = bang.copy()
    df["doanh_thu"] = df["so_luong"] * df["don_gia"]
    return df
    raise NotImplementedError


def loc_danh_muc(bang, ten):
    """Bài 2. Các hàng có danh_muc == ten."""
    # TODO: lọc bằng điều kiện
    df = bang.copy()
    return df[df["danh_muc"] == ten]
    raise NotImplementedError


def ti_le_thieu(bang):
    """Bài 3. Tỉ lệ ô trống của từng cột.

    Mỗi cột cho MỘT con số: số ô trống / số hàng.
    Kết quả là Series: index là tên cột, giá trị
    từ 0 (không trống ô nào) đến 1 (trống hết).

    >>> bang = pd.DataFrame({"a": [1, None, 3, None],
    ...                      "b": [5, 6, 7, 8]})
    >>> ti_le_thieu(bang)
    a    0.5
    b    0.0
    dtype: float64

    Với don_hang.csv: so_luong và don_gia là
    0.0625 (1 ô trống / 16 hàng), các cột khác 0.
    """
    # TODO: isna() rồi mean()
    df = bang.copy()
    dem = df.isna().mean()
    return dem
    raise NotImplementedError


def dt_theo_danh_muc(bang):
    """Bài 4. Tổng doanh_thu mỗi danh_muc,
    giảm dần. bang đã có cột doanh_thu (bài 1).

    >>> bang = pd.DataFrame({
    ...     "danh_muc": ["Sách", "Điện tử", "Sách"],
    ...     "doanh_thu": [10, 50, 30]})
    >>> dt_theo_danh_muc(bang)
    danh_muc
    Điện tử    50
    Sách       40
    Name: doanh_thu, dtype: int64
    """
    # TODO: groupby, sum, sort_values
    df = bang.copy()
    dem = df.groupby("danh_muc")["doanh_thu"].sum()
    return dem.sort_values(ascending=False)
    raise NotImplementedError


def dt_theo_thanh_pho(don, kh):
    """Bài 5. Tổng doanh thu mỗi thanh_pho,
    giảm dần. Chỉ giữ đơn có khách trong kh.

    >>> don = pd.DataFrame({
    ...     "ma_kh": ["K1", "K2", "K1", "K9"],
    ...     "so_luong": [2, 1, 1, 5],
    ...     "don_gia": [10, 30, 5, 1]})
    >>> kh = pd.DataFrame({"ma_kh": ["K1", "K2"],
    ...                    "thanh_pho": ["Hà Nội", "Huế"]})
    >>> dt_theo_thanh_pho(don, kh)
    thanh_pho
    Huế       30
    Hà Nội    25
    Name: doanh_thu, dtype: int64

    K1 (Hà Nội): 2 x 10 + 1 x 5 = 25. K2 (Huế): 30.
    Đơn của K9 bị bỏ vì K9 không có trong kh.
    """
    # TODO: merge, doanh thu, groupby
    df_don = don.copy()
    df_kh = kh.copy()
    df_don["doanh_thu"] = df_don["so_luong"]* df_don["don_gia"]
    dem = df_don.groupby("ma_kh")["doanh_thu"].sum()

    gop = df_kh.merge(dem, on="ma_kh")
    kq = gop.groupby("thanh_pho")["doanh_thu"].sum()
    return kq.sort_values( ascending=False)
    raise NotImplementedError


def chay_thu(ten, ham, *tham_so):
    """In kết quả một bài trên dữ liệu thật (không phải test)."""
    print(f"\n=== {ten} ===")
    try:
        print(ham(*tham_so))
    except NotImplementedError:
        print("chưa làm")


if __name__ == "__main__":
    DATA = Path(__file__).parent / "data"
    don = pd.read_csv(DATA / "don_hang.csv")
    kh = pd.read_csv(DATA / "khach_hang.csv")
    print("Bảng đơn hàng:", don.shape)
    print(don.head())
    print("\nBảng khách hàng:", kh.shape)
    print(kh)

    chay_thu("Bài 1: them_doanh_thu", them_doanh_thu, don)
    chay_thu("Bài 2: loc_danh_muc", loc_danh_muc, don, "Điện tử")
    chay_thu("Bài 3: ti_le_thieu", ti_le_thieu, don)
    try:
        don_co_dt = them_doanh_thu(don)
        chay_thu("Bài 4: dt_theo_danh_muc", dt_theo_danh_muc, don_co_dt)
    except NotImplementedError:
        print("\n=== Bài 4: dt_theo_danh_muc ===\ncần làm bài 1 trước")
    chay_thu("Bài 5: dt_theo_thanh_pho", dt_theo_thanh_pho, don, kh)
