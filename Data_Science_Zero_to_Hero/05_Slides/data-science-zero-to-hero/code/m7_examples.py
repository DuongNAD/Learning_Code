"""Ví dụ Module 7: khám dữ liệu, làm sạch, tương quan.

Mọi dữ liệu nhà đất ở đây là dữ liệu MÔ PHỎNG.
Chạy cả file:  python m7_examples.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

THU_MUC = Path(__file__).parent
FILE_THO = THU_MUC / "data" / "nha_dat_tho.csv"
FILE_SACH = THU_MUC / "data" / "nha_dat.csv"
HINH = THU_MUC / "hinh"


# ===== Bài 7.1: khám dữ liệu (chỉ xem, không sửa) =====

def kham_bang(df):
    print(df.shape)                    # 1. kích thước
    print(df.dtypes)                   # 2. kiểu từng cột
    print(df.isna().sum())             # 3. ô trống
    print(df.duplicated().sum())       # 4. hàng trùng


def kham_gia_tri(df):
    dem = df["quan"].value_counts()    # 5. giá trị cột chữ
    print(list(dem.index))
    print(dem)
    so = df[["dien_tich", "tuoi_nha"]]
    print(so.describe())               # 6. min, max cột số
    la = df[df["dien_tich"] > 300]     # 8. so với đời thường
    print(la[["ma_nha", "dien_tich", "gia"]])


def dem_trung(cac_hang):
    """Đếm hàng lặp lại, bằng Python thường.

    >>> dem_trung(["N1", "N2", "N1"])
    1
    """
    da_thay = []
    so_trung = 0
    for hang in cac_hang:
        if hang in da_thay:
            so_trung = so_trung + 1
        else:
            da_thay.append(hang)
    return so_trung


# ===== Bài 7.2: làm sạch =====

def doi_mot_gia(chu):
    """Đổi một giá viết bằng chữ thành số.

    >>> doi_mot_gia(" 2.850 triệu ")
    2850
    """
    gon = chu.strip()
    bo_don_vi = gon.replace(" triệu", "")
    bo_cham = bo_don_vi.replace(".", "")
    return int(bo_cham)


def doi_cot_gia(cot):
    gon = cot.str.strip()
    bo_don_vi = gon.str.replace(" triệu", "")
    bo_cham = bo_don_vi.str.replace(".", "")
    return bo_cham.astype(int)


def lam_sach(df_tho):
    """Trả về bảng sạch mới. Không sửa bảng gốc."""
    df = df_tho.copy()
    # 1. chữ: tên quận và giá
    df["quan"] = df["quan"].str.strip().str.lower()
    df["gia"] = doi_cot_gia(df["gia"])
    # 2. hàng trùng
    df = df.drop_duplicates()
    # 3. diện tích gõ thừa số 0
    sai = df["dien_tich"] > 300
    df.loc[sai, "dien_tich"] = df.loc[sai, "dien_tich"] / 10
    # 4. ô trống: điền trung vị
    for cot in ["dien_tich", "tuoi_nha"]:
        giua = df[cot].median()
        df[cot] = df[cot].fillna(giua)
    return df


def kiem_bang_sach(df):
    """Dừng ngay với lời báo nếu bảng còn lỗi."""
    assert df.duplicated().sum() == 0, "còn hàng trùng"
    assert df.isna().sum().sum() == 0, "còn ô trống"
    assert len(df["quan"].value_counts()) == 4, "tên quận"
    assert df["dien_tich"].max() <= 300, "diện tích lạ"
    assert df["gia"].min() > 0, "giá phải là số dương"
    print("Bảng đạt 5 phép kiểm")


# ===== Bài 7.3: tương quan =====

def dau_do_lech(xs, ys):
    """Mô phỏng: hai cột lệch khỏi trung bình cùng phía không?"""
    tb_x = sum(xs) / len(xs)
    tb_y = sum(ys) / len(ys)
    tong = 0
    tong_x = 0
    tong_y = 0
    for i in range(len(xs)):
        dx = xs[i] - tb_x
        dy = ys[i] - tb_y
        tich = dx * dy
        tong = tong + tich
        tong_x = tong_x + dx ** 2
        tong_y = tong_y + dy ** 2
    r = tong / (tong_x * tong_y) ** 0.5
    return round(r, 2)


def tao_ngay_he(so_ngay=365, seed=7):
    """MÔ PHỎNG: trời nóng làm tăng cả kem lẫn đuối nước."""
    rng = np.random.default_rng(seed)
    nhiet = rng.uniform(18, 38, so_ngay).round(1)
    kem = (20 * nhiet + rng.normal(0, 60, so_ngay)).round()
    vu = (0.3 * nhiet - 4 + rng.normal(0, 1.2, so_ngay))
    vu = np.clip(vu, 0, None).round()
    return pd.DataFrame(
        {"nhiet_do": nhiet, "kem": kem, "duoi_nuoc": vu})


def phat_hien(df):
    print(df["dien_tich"].corr(df["gia"]).round(2))
    nho = df[df["dien_tich"] <= 60]
    lon = df[df["dien_tich"] > 90]
    print(len(nho), nho["gia"].median())
    print(len(lon), lon["gia"].median())
    print(df.groupby("quan")["gia"].median())
    print(df["cach_trung_tam"].corr(df["gia"]).round(2))
    gan = df[df["cach_trung_tam"] < 5]
    xa = df[df["cach_trung_tam"] > 10]
    print(len(gan), gan["gia"].median())
    print(len(xa), xa["gia"].median())


def ve_hinh():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    def luu(fig, ten):
        fig.tight_layout()
        fig.savefig(HINH / ten, dpi=150)
        plt.close(fig)

    plt.rcParams["font.size"] = 13
    tho = pd.read_csv(FILE_THO)
    sach = pd.read_csv(FILE_SACH)
    moi = lam_sach(tho)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(tho["dien_tich"].dropna(), bins=40)
    ax.set_title("Vài căn nằm rất xa phần còn lại")
    ax.set_xlabel("Diện tích trong bản thô (m2)")
    ax.set_ylabel("Số hàng")
    luu(fig, "m7_dien_tich_tho.png")

    goc = tho.drop_duplicates()["dien_tich"].copy()
    goc[goc > 300] = goc[goc > 300] / 10
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5), sharey=True)
    khoang = range(20, 151, 5)
    axes[0].hist(goc.dropna(), bins=khoang)
    axes[0].set_title("Trước khi điền")
    axes[1].hist(moi["dien_tich"], bins=khoang)
    axes[1].set_title("Sau khi điền: cột 76 cao vọt")
    for ax in axes:
        ax.set_xlabel("Diện tích (m2)")
    axes[0].set_ylabel("Số căn")
    luu(fig, "m7_dien_trung_vi.png")

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(sach["dien_tich"], sach["gia"], s=16, alpha=0.6)
    ax.set_title("Nhà rộng hơn thường có giá cao hơn")
    ax.set_xlabel("Diện tích (m2)")
    ax.set_ylabel("Giá (triệu đồng)")
    luu(fig, "m7_dien_tich_gia.png")

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter([16, 20, 24, 28, 32, 36],
               [20, 50, 70, 70, 50, 20], s=110)
    ax.set_title("Liên hệ rõ ràng, nhưng r = 0")
    ax.set_xlabel("Nhiệt độ (độ C)")
    ax.set_ylabel("Số người ra công viên")
    luu(fig, "m7_duong_cong.png")

    he = tao_ngay_he()
    fig, ax = plt.subplots(figsize=(8, 5))
    cham = ax.scatter(he["kem"], he["duoi_nuoc"], s=16,
                      c=he["nhiet_do"], cmap="coolwarm")
    fig.colorbar(cham, label="Nhiệt độ (độ C)")
    ax.set_title("Cùng tăng, vì cùng theo trời nóng")
    ax.set_xlabel("Số que kem bán trong ngày")
    ax.set_ylabel("Số vụ đuối nước trong ngày")
    luu(fig, "m7_kem_duoi_nuoc.png")

    tv = sach.groupby("quan")["gia"].median()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(tv.index, tv.values)
    ax.set_title("Quận A có giá giữa cao nhất")
    ax.set_ylabel("Trung vị giá (triệu đồng)")
    luu(fig, "m7_gia_theo_quan.png")

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(sach["cach_trung_tam"], sach["gia"],
               s=16, alpha=0.6)
    ax.set_title("Xa trung tâm: giá giảm nhẹ, rất phân tán")
    ax.set_xlabel("Cách trung tâm (km)")
    ax.set_ylabel("Giá (triệu đồng)")
    luu(fig, "m7_cach_gia.png")


if __name__ == "__main__":
    tho = pd.read_csv(FILE_THO)
    kham_bang(tho)
    kham_gia_tri(tho)
    sach = lam_sach(tho)
    kiem_bang_sach(sach)
    phat_hien(pd.read_csv(FILE_SACH))
    ve_hinh()
