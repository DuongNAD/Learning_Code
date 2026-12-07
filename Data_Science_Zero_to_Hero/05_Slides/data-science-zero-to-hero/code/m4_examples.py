"""Ví dụ Module 4: trực quan hóa bằng Matplotlib.

Dữ liệu: data/ban_hang.csv, bán hàng MÔ PHỎNG năm 2025
(sinh bằng data/tao_ban_hang.py), đơn giá: nghìn đồng.
Chạy: python m4_examples.py  (ảnh lưu vào thư mục hinh/)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

THU_MUC = Path(__file__).parent
HINH = THU_MUC / "hinh"
df = pd.read_csv(THU_MUC / "data" / "ban_hang.csv")
df["doanh_thu"] = df["so_luong"] * df["don_gia"]


def ve_so_don(bang, ax):
    """Cột: danh mục nào có nhiều đơn nhất?"""
    dem = bang.groupby("danh_muc")["ma_don"].count()
    dem = dem.sort_values(ascending=False)
    ax.bar(dem.index, dem.values)
    dau = dem.index[0]
    ax.set_title(f"Nhiều đơn nhất: {dau}, {dem.iloc[0]} đơn")
    ax.set_xlabel("Danh mục")
    ax.set_ylabel("Số đơn")
    ax.tick_params(axis="x", labelrotation=30)
    return ax


def ve_phan_phoi(bang, ax):
    """Histogram: một đơn thường đáng bao nhiêu tiền?"""
    ax.hist(bang["doanh_thu"], bins=20)
    giua = bang["doanh_thu"].median()
    ax.set_title(f"Một nửa số đơn dưới {giua:.0f} nghìn đồng")
    ax.set_xlabel("Doanh thu một đơn (nghìn đồng)")
    ax.set_ylabel("Số đơn")
    return ax


def ve_xu_huong(bang, ax):
    """Đường: số đơn thay đổi thế nào qua các tháng?"""
    thang = bang["ngay"].str[5:7]
    dem = bang.groupby(thang)["ma_don"].count()
    ax.plot(dem.index, dem.values, marker="o")
    ax.set_title("Số đơn tăng vọt vào tháng 11 và 12")
    ax.set_xlabel("Tháng (năm 2025)")
    ax.set_ylabel("Số đơn")
    return ax


def ve_quan_he(bang, ax):
    """Phân tán: hàng càng đắt thì mua càng ít cái?"""
    ax.scatter(bang["don_gia"], bang["so_luong"], alpha=0.4)
    ax.set_title("Hàng càng đắt, mỗi đơn mua càng ít cái")
    ax.set_xlabel("Đơn giá (nghìn đồng)")
    ax.set_ylabel("Số lượng mỗi đơn (cái)")
    return ax


def ve_hop(bang, ax):
    """Hộp: mỗi danh mục thường mua mấy cái một đơn?"""
    ten = bang["danh_muc"].unique()
    nhom = []
    for t in ten:
        nhom.append(bang[bang["danh_muc"] == t]["so_luong"])
    ax.boxplot(nhom, tick_labels=ten)
    ax.set_title("Văn phòng phẩm: mỗi đơn mua nhiều cái nhất")
    ax.set_xlabel("Danh mục")
    ax.set_ylabel("Số lượng mỗi đơn (cái)")
    ax.tick_params(axis="x", labelrotation=30)
    return ax


def tron_va_cot(bang):
    """Một Figure, hai Axes: cùng số liệu, tròn và cột."""
    dem = bang.groupby("danh_muc")["ma_don"].count()
    dem = dem.sort_values(ascending=False)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.5))
    axs[0].pie(dem.values, labels=dem.index)
    axs[0].set_title("Tròn: lát nào to hơn?")
    axs[1].bar(dem.index, dem.values)
    axs[1].set_title("Cột đã sắp xếp: thấy ngay thứ tự")
    axs[1].set_ylabel("Số đơn")
    axs[1].tick_params(axis="x", labelrotation=45)
    return fig


def truc_cat_ngon(bang):
    """Cùng ba cột: trục y bị cắt và trục y từ 0."""
    dem = bang.groupby("danh_muc")["ma_don"].count()
    dem = dem.sort_values(ascending=False).head(3)
    fig, axs = plt.subplots(1, 2, figsize=(10, 4))
    for ax in axs:
        ax.bar(dem.index, dem.values)
        ax.set_ylabel("Số đơn")
    axs[0].set_ylim(125, 142)
    axs[0].set_title("Trục y bắt đầu từ 125")
    axs[1].set_title("Trục y bắt đầu từ 0")
    return fig


if __name__ == "__main__":
    HINH.mkdir(exist_ok=True)
    cac_ham = {"so_don": ve_so_don, "phan_phoi": ve_phan_phoi,
               "xu_huong": ve_xu_huong, "quan_he": ve_quan_he,
               "hop": ve_hop}
    for ten, ham in cac_ham.items():
        fig, ax = plt.subplots(figsize=(7, 4.5))
        ham(df, ax)
        fig.savefig(HINH / f"{ten}.png", dpi=150, bbox_inches="tight")
        plt.close(fig)
    tron_va_cot(df).savefig(HINH / "tron_va_cot.png", dpi=150,
                            bbox_inches="tight")
    truc_cat_ngon(df).savefig(HINH / "truc_cat.png", dpi=150,
                              bbox_inches="tight")

    print(df.shape)
    fig, axs = plt.subplots(1, 2)
    print(axs.shape)
    fig, ax = plt.subplots()
    ve_phan_phoi(df, ax)
    print(len(ax.patches))
    print(ax.get_title())
