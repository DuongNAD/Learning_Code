"""Bài tập Module 2: NumPy.

Không dùng vòng for: test sẽ kiểm tra.
Chạy: python -m pytest test_m2_exercises.py
"""
import numpy as np


def c_sang_f(mang_c):
    """Bài 1. Đổi độ C sang độ F.
    Công thức: F = C * 9 / 5 + 32.

    >>> c_sang_f(np.array([0.0, 100.0]))
    array([ 32., 212.])
    """
    new_numpy = np.array(mang_c)
    new_numpy = new_numpy * 9 /5 +32
    return new_numpy
    # TODO: một phép tính trên cả mảng
    raise NotImplementedError


def ngay_nong(mang_c, nguong=30):
    """Bài 2. Lấy các nhiệt độ >= nguong.

    >>> ngay_nong(np.array([28, 31, 30]))
    array([31, 30])
    """
    # TODO: lọc bằng điều kiện
    new_numpy = np.array(mang_c)
    new_numpy = new_numpy[new_numpy >= nguong]
    return new_numpy
    raise NotImplementedError


def so_ngay_nong(mang_c, nguong=30):
    """Bài 3. Đếm số ngày >= nguong.

    >>> so_ngay_nong(np.array([28, 31, 30]))
    2
    """
    # TODO: trả về int
    new_numpy = np.array(mang_c)
    n = len(new_numpy[new_numpy >= nguong])
    return n
    raise NotImplementedError


def tb_theo_tuan(bang):
    """Bài 4. bang có shape (so_tuan, 7).
    Trả về nhiệt độ trung bình của mỗi tuần.

    >>> tb_theo_tuan(np.ones((2, 7)))
    array([1., 1.])
    """
    # TODO: mean với axis phù hợp
    new_numpy = np.array(bang)
    new_array = new_numpy.mean(axis=1)
    return new_array
    raise NotImplementedError


def chuan_hoa(mang):
    """Bài 5. Chuẩn hóa: (x - mean) / std.
    Kết quả có trung bình 0, độ lệch 1.
    """
    # TODO: dùng mean() và std()
    arr = np.asarray(mang, dtype=float)
    return (arr - arr.mean()) / arr.std()
    raise NotImplementedError
