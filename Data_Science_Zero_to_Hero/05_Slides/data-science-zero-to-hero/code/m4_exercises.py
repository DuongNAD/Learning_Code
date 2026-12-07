"""Bài tập Module 4: trực quan hóa bằng Matplotlib.

Dữ liệu: data/ban_hang.csv (mô phỏng, đơn giá: nghìn đồng).
Mỗi hàm nhận bảng `bang` (đã có cột doanh_thu) và một vùng
vẽ `ax`, vẽ lên ax rồi trả về ax.
Biểu đồ nào cũng cần: tiêu đề là câu trả lời, nhãn hai trục,
đơn vị trong nhãn trục (nghìn đồng, cái).
Chạy test: python -m pytest test_m4_exercises.py
Xem biểu đồ của bạn: python m4_exercises.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def ve_so_luong(bang, ax):
    """Bài 1. Histogram cột so_luong.
    Câu hỏi: một đơn thường mua mấy cái?
    Dùng bins=10. Trục x ghi đơn vị cái.
    """
    # TODO: ax.hist, tiêu đề, nhãn trục
    raise NotImplementedError


def ve_dt_danh_muc(bang, ax):
    """Bài 2. Cột đứng (ax.bar): tổng
    doanh_thu mỗi danh_muc, cột cao nhất
    bên trái. Trục y ghi "nghìn đồng".
    """
    # TODO: groupby, sum, sắp xếp, ax.bar
    raise NotImplementedError


def ve_dt_theo_thang(bang, ax):
    """Bài 3. Đường (ax.plot): tổng
    doanh_thu mỗi tháng, từ 01 đến 12.
    Trục y ghi "nghìn đồng".
    """
    # TODO: lấy tháng như ví dụ ve_xu_huong
    raise NotImplementedError


def ve_khach(bang, ax):
    """Bài 4. Phân tán (ax.scatter), mỗi
    điểm là một khách. Trục x: số đơn của
    khách. Trục y: tổng doanh_thu của
    khách đó (nghìn đồng).
    """
    # TODO: hai lần groupby theo ma_kh
    raise NotImplementedError


def ve_hop_dt(bang, ax):
    """Bài 5. Hộp (ax.boxplot): doanh_thu
    mỗi đơn, một hộp cho mỗi danh_muc,
    tên danh mục dưới hộp.
    Trục y ghi "nghìn đồng".
    """
    # TODO: giống ví dụ ve_hop, đổi cột
    raise NotImplementedError


if __name__ == "__main__":
    THU_MUC = Path(__file__).parent
    df = pd.read_csv(THU_MUC / "data" / "ban_hang.csv")
    df["doanh_thu"] = df["so_luong"] * df["don_gia"]
    cac_bai = [ve_so_luong, ve_dt_danh_muc, ve_dt_theo_thang,
               ve_khach, ve_hop_dt]
    fig, axs = plt.subplots(2, 3, figsize=(18, 10))
    for ax, bai in zip(axs.flat, cac_bai):
        try:
            bai(df, ax)
        except NotImplementedError:
            ax.set_title(f"{bai.__name__}: chưa làm")
    axs[1, 2].axis("off")
    fig.tight_layout()
    (THU_MUC / "hinh").mkdir(exist_ok=True)
    fig.savefig(THU_MUC / "hinh" / "bai_tap.png", dpi=100)
    print("Đã lưu hinh/bai_tap.png")
