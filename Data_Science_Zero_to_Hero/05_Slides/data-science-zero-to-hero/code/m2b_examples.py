"""Ví dụ thêm cho Bài 2.1 và 2.2: NumPy, giải thích chậm.

Chạy từ trong thư mục code:  python m2b_examples.py
Mọi số liệu trong file này là số liệu mô phỏng.
"""
import time

import numpy as np

# Bài 2.1
diem = np.array([7.5, 9.0, 4.0, 6.5, 8.0])
bang = np.array([[7.0, 8.5, 6.0, 9.0],
                 [5.5, 6.0, 7.5, 8.0],
                 [9.0, 9.5, 8.0, 7.0]])


def loc_hai_buoc():
    mat_na = diem >= 8
    print(mat_na)
    print(diem[mat_na])


def axis_tren_bang():
    print(bang.sum())
    print(bang.sum(axis=0))
    print(bang.sum(axis=1))


# Bài 2.2, mẫu 1: đổi cả mảng theo một công thức
def tien_taxi():
    so_km = np.array([2, 5, 10])
    gia = so_km * 12 + 10
    print(gia)


# Mẫu 2: lọc các phần tử thỏa điều kiện
def dem_ngu_it():
    gio_ngu = np.array([7, 5, 8, 4, 6, 5])
    it = gio_ngu < 6
    print(gio_ngu[it])


# Mẫu 3: đếm True bằng sum
def dem_true():
    da_ban = np.array([12, 0, 7, 0, 3])
    het_cho = da_ban == 0
    print(het_cho)
    print(het_cho.sum())


# Mẫu 4: một số cho mỗi hàng
def tong_moi_quan():
    doanh_thu = np.array([[3, 4, 5],
                          [6, 2, 1]])
    print(doanh_thu.shape)
    print(doanh_thu.sum(axis=1))


# Mẫu 5: độ trải và chuẩn hóa, từng bước
def chuan_hoa_tung_buoc():
    cao = np.array([150.0, 160.0, 170.0])
    tb = cao.mean()
    lech = cao - tb
    do_lech = cao.std()
    z = lech / do_lech
    print(tb, lech)
    print(round(float(do_lech), 2))
    print(np.round(z, 2))


def do_lech_chuan_tay(ds):
    """Mô phỏng std bằng Python thuần."""
    tb = sum(ds) / len(ds)
    tong = 0
    for x in ds:
        tong = tong + (x - tb) ** 2
    phuong_sai = tong / len(ds)
    return phuong_sai ** 0.5


def do_thoi_gian():
    ds = list(range(1_000_000))
    mang = np.arange(1_000_000)
    bat_dau = time.perf_counter()
    tong = 0
    for x in ds:
        tong = tong + x
    print("for:  ", time.perf_counter() - bat_dau)
    bat_dau = time.perf_counter()
    mang.sum()
    print("numpy:", time.perf_counter() - bat_dau)


if __name__ == "__main__":
    loc_hai_buoc()
    axis_tren_bang()
    tien_taxi()
    dem_ngu_it()
    dem_true()
    tong_moi_quan()
    chuan_hoa_tung_buoc()
    print(do_lech_chuan_tay([2, 4, 9]))
    do_thoi_gian()
