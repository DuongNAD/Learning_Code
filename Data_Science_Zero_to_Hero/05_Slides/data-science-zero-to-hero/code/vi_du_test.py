"""Ví dụ cho Bài 1.6. Hàm tong_tien CỐ Ý viết sai."""


def gia_sau_giam(gia, giam):
    """Giá sau khi trừ số tiền giảm."""
    return gia - giam


def tong_tien(ds_gia):
    """Tổng tiền các món trong list."""
    tong = 0
    for gia in ds_gia:
        tong = tong + gia
        return tong
