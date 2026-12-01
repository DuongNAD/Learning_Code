"""Ví dụ Module 3: pandas.

Dữ liệu là bảng bán hàng nhỏ tự soạn (mô phỏng),
đơn giá tính bằng nghìn đồng.
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "don_hang.csv")
kh = pd.read_csv(DATA / "khach_hang.csv")


def xem_nhanh(bang):
    """In kích thước, vài hàng đầu và kiểu cột."""
    print(bang.shape)
    print(bang.head(3))
    print(bang.dtypes)


def mua_nhieu(bang, toi_thieu):
    """Các đơn có so_luong >= toi_thieu."""
    dk = bang["so_luong"] >= toi_thieu
    return bang[dk]


def so_don_theo_khach(bang):
    """Mỗi khách đặt bao nhiêu đơn, nhiều nhất trước."""
    dem = bang.groupby("ma_kh")["ma_don"].count()
    return dem.sort_values(ascending=False)


if __name__ == "__main__":
    xem_nhanh(df)
    print(df["san_pham"].head(3))
    print(mua_nhieu(df, 8)[["ma_don", "so_luong"]])
    print(df.isna().sum())
    print(df["so_luong"].mean())
    print(so_don_theo_khach(df).head(3))
    gop = df.merge(kh, on="ma_kh", how="inner")
    print(len(df), len(gop))
