"""Bài tập Module 5: thống kê.

Dữ liệu: data/ban_hang.csv (mô phỏng, đơn giá: nghìn đồng).
Hàm mẫu gần giống từng bài nằm trong m5_examples.py.
Chạy test: python -m pytest test_m5_exercises.py
Chạy thử trên dữ liệu thật: python m5_exercises.py
"""
import math
from pathlib import Path

import numpy as np
import pandas as pd

from m5_examples import khoang_tin_cay, p_hoan_vi


def do_lech_chuan_mau(ds):
    """Bài 1. Độ lệch chuẩn MẪU: chia cho n - 1 (ddof=1).
    Tính tay, không dùng np.std, np.var, .std(), .var().

    >>> round(do_lech_chuan_mau([2, 4, 4, 4, 5, 5, 7, 9]), 3)
    2.138
    """
    # TODO: như do_lech_chuan_tay, đổi đúng một chỗ
    raise NotImplementedError


def tom_tat(cot):
    """Bài 2. Tóm tắt một cột số (pandas Series) thành dict
    có 3 khóa: "trung_binh", "trung_vi", "do_lech_chuan".
    Độ lệch chuẩn dùng ddof=1 (mặc định của pandas).

    Ví dụ: tom_tat(pd.Series([1, 2, 3, 10])) cho
    trung_binh 4.0, trung_vi 2.5, do_lech_chuan khoảng 4.08.
    """
    # TODO: .mean(), .median(), .std()
    raise NotImplementedError


def ktc_danh_muc(bang, ten):
    """Bài 3. Khoảng tin cậy 95% cho doanh_thu trung bình
    của các đơn có danh_muc == ten. Trả về (thap, cao).
    bang đã có cột doanh_thu.
    """
    # TODO: lọc như bài 2 Module 3, rồi dùng khoang_tin_cay
    raise NotImplementedError


def ti_le_chua(so_lan, n, seed):
    """Bài 4. Tổng thể biết trước: phân phối chuẩn có trung
    bình thật 50, độ lệch chuẩn 10. Lặp so_lan lần:
    rút một mẫu n số bằng rng.normal(50, 10, n), tính khoảng
    tin cậy 95% (khoang_tin_cay nhận pandas Series), xem
    khoảng có chứa 50 không.
    Trả về tỉ lệ số khoảng chứa 50, từ 0 đến 1.
    """
    # TODO: rng = np.random.default_rng(seed), một vòng for
    raise NotImplementedError


def kiem_dinh_sale(bang):
    """Bài 5. Đơn tháng 11-12 (mùa sale) có doanh thu trung
    bình khác các tháng còn lại không?
    Trả về (chenh, p):
    - chenh: trung bình nhóm sale trừ trung bình nhóm còn lại
    - p: p-value bằng p_hoan_vi (để mặc định so_lan, seed)
    bang đã có cột doanh_thu.
    """
    # TODO: lấy tháng như ve_xu_huong ở Module 4, tách hai nhóm
    raise NotImplementedError


def chay_thu(ten, ham, *tham_so):
    """In kết quả một bài trên dữ liệu thật (không phải test)."""
    print(f"\n=== {ten} ===")
    try:
        print(ham(*tham_so))
    except NotImplementedError:
        print("chưa làm")


if __name__ == "__main__":
    THU_MUC = Path(__file__).parent
    df = pd.read_csv(THU_MUC / "data" / "ban_hang.csv")
    df["doanh_thu"] = df["so_luong"] * df["don_gia"]
    chay_thu("Bài 1: do_lech_chuan_mau", do_lech_chuan_mau,
             [2, 4, 4, 4, 5, 5, 7, 9])
    chay_thu("Bài 2: tom_tat", tom_tat, df["doanh_thu"])
    chay_thu("Bài 3: ktc_danh_muc", ktc_danh_muc, df, "Điện tử")
    chay_thu("Bài 4: ti_le_chua", ti_le_chua, 1000, 50, 0)
    chay_thu("Bài 5: kiem_dinh_sale", kiem_dinh_sale, df)
