"""Bài tập Module 1: Python căn bản.

Viết code vào chỗ TODO của từng hàm, rồi chạy:
    python -m pytest test_m1_exercises.py
Ghi dự đoán ra giấy trước khi chạy.
"""


def dem_dat(ds_diem, nguong=5):
    """Bài 1. Đếm số điểm >= nguong.

    >>> dem_dat([4, 5, 9])
    2
    """
    # TODO: vòng for + một biến đếm
    raise NotImplementedError


def trung_binh(ds_so):
    """Bài 2. Trung bình cộng; list rỗng -> 0.0.

    >>> trung_binh([2, 4, 9])
    5.0
    """
    # TODO: cộng dồn rồi chia cho số phần tử
    raise NotImplementedError


def phan_loai_nhiet_do(t):
    """Bài 3. Dưới 15: "Lạnh".
    Từ 15 đến dưới 25: "Mát". Từ 25: "Nóng".

    >>> phan_loai_nhiet_do(18)
    'Mát'
    """
    # TODO: if / elif / else
    raise NotImplementedError


def dem_tan_suat(ds_tu):
    """Bài 4. Đếm số lần mỗi từ.

    >>> dem_tan_suat(["a", "b", "a"])
    {'a': 2, 'b': 1}
    """
    # TODO: dict rỗng, duyệt, tăng đếm
    raise NotImplementedError


def loc_san_pham(ds_san_pham, gia_toi_da):
    """Bài 5. Mỗi sản phẩm: {"ten": ..., "gia": ...}.
    Trả về list tên có giá <= gia_toi_da,
    giữ nguyên thứ tự.

    >>> sp = [{"ten": "But", "gia": 5},
    ...       {"ten": "Vo", "gia": 12}]
    >>> loc_san_pham(sp, 10)
    ['But']
    """
    # TODO: duyệt list, kiểm tra giá, append tên
    raise NotImplementedError
