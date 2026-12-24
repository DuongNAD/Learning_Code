"""Ví dụ Module 11: phân cụm k-means.

Sáu điểm và 12 khách trong file này là số TỰ ĐẶT để dễ nhìn.
data/ban_hang.csv là bán hàng MÔ PHỎNG năm 2025 (đơn giá:
nghìn đồng), sinh bằng data/tao_ban_hang.py.
Chạy: python m11_examples.py  (ảnh lưu vào thư mục hinh/)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

THU_MUC = Path(__file__).parent
HINH = THU_MUC / "hinh"

SAU_DIEM = [[1, 1], [2, 1], [1, 2], [6, 5], [7, 6], [6, 7]]
TAM_DAU = [[1, 1], [2, 1]]

# 12 khách tự đặt: [tuổi, chi tiêu mỗi tháng (nghìn đồng)]
KHACH = [[20, 150], [22, 820], [23, 480], [21, 310],
         [24, 700], [19, 560], [55, 200], [58, 760],
         [52, 450], [60, 330], [54, 640], [57, 530]]


# ---------- Bài 11.1: k-means bằng Python thường ----------

def kmeans_tay(diem, tam, so_vong):
    """Lặp so_vong lần: gán vào tâm gần nhất, dời tâm."""
    for vong in range(so_vong):
        nhan = []
        for p in diem:
            d0 = ((p[0] - tam[0][0]) ** 2
                  + (p[1] - tam[0][1]) ** 2) ** 0.5
            d1 = ((p[0] - tam[1][0]) ** 2
                  + (p[1] - tam[1][1]) ** 2) ** 0.5
            if d0 <= d1:
                nhan.append(0)
            else:
                nhan.append(1)
        tam = []
        for cum in [0, 1]:
            tong_x = 0
            tong_y = 0
            so = 0
            for i in range(len(diem)):
                if nhan[i] == cum:
                    tong_x = tong_x + diem[i][0]
                    tong_y = tong_y + diem[i][1]
                    so = so + 1
            tam.append([tong_x / so, tong_y / so])
    return nhan, tam


# ---------- Bài 11.1: inertia, elbow, chuẩn hóa ----------

def ba_dam_diem():
    """90 điểm mô phỏng quanh ba chỗ (seed cố định)."""
    rng = np.random.default_rng(3)
    cho = [[2, 2], [8, 3], [5, 8]]
    return np.vstack([rng.normal(c, 0.9, size=(30, 2)) for c in cho])


def cac_inertia(X, toi_da=7):
    """Inertia khi số cụm là 1, 2, ..., toi_da."""
    ket_qua = []
    for k in range(1, toi_da + 1):
        mo_hinh = KMeans(n_clusters=k, n_init=10, random_state=0)
        mo_hinh.fit(X)
        ket_qua.append(mo_hinh.inertia_)
    return ket_qua


def chia_khach(chuan_hoa):
    """Chia 12 khách làm 2 cụm, có hoặc không chuẩn hóa."""
    X = np.array(KHACH)
    if chuan_hoa:
        X = StandardScaler().fit_transform(X)
    mo_hinh = KMeans(n_clusters=2, n_init=10, random_state=0)
    return mo_hinh.fit_predict(X)


def inertia_mot_lan(X, seed):
    """Chỉ xuất phát một lần, từ tâm chọn ngẫu nhiên."""
    mo_hinh = KMeans(n_clusters=3, init="random", n_init=1,
                     random_state=seed)
    mo_hinh.fit(X)
    return round(mo_hinh.inertia_, 1)


# ---------- Bài 11.2: RFM ----------

def doc_don_hang():
    don = pd.read_csv(THU_MUC / "data" / "ban_hang.csv")
    don["ngay"] = pd.to_datetime(don["ngay"])
    don["tien"] = don["so_luong"] * don["don_gia"]
    return don


def bang_rfm(don, ngay_moc):
    """Một dòng mỗi khách: số ngày, số đơn, tổng tiền."""
    bang = don.groupby("ma_kh").agg(
        lan_cuoi=("ngay", "max"),
        so_don=("ma_don", "count"),
        tong_tien=("tien", "sum"),
    )
    cach = pd.to_datetime(ngay_moc) - bang["lan_cuoi"]
    bang["so_ngay"] = cach.dt.days
    return bang[["so_ngay", "so_don", "tong_tien"]]


def rfm_bang_tay(don_nho, ngay_moc):
    """Mô phỏng bằng Python: gom từng đơn theo khách.
    don_nho: list [ma_kh, ngay_thu, tien]."""
    so = {}
    for ma, ngay, tien in don_nho:
        if ma not in so:
            so[ma] = [ngay_moc - ngay, 0, 0]
        if ngay_moc - ngay < so[ma][0]:
            so[ma][0] = ngay_moc - ngay
        so[ma][1] = so[ma][1] + 1
        so[ma][2] = so[ma][2] + tien
    return so


def phan_cum(rfm, so_cum):
    """Chuẩn hóa ba cột rồi chia cụm."""
    X = StandardScaler().fit_transform(rfm)
    mo_hinh = KMeans(n_clusters=so_cum, n_init=10, random_state=0)
    return mo_hinh.fit_predict(X)


def mo_ta_cum(rfm, so_cum):
    """Số khách và trung bình ba cột của mỗi cụm."""
    bang = rfm.copy()
    bang["cum"] = phan_cum(rfm, so_cum)
    return bang.groupby("cum").agg(
        so_khach=("so_don", "count"),
        so_ngay=("so_ngay", "mean"),
        so_don=("so_don", "mean"),
        tong_tien=("tong_tien", "mean"),
    ).round(1)


# ---------- Hình cho slide ----------

def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(HINH / ten)
    plt.close(fig)


def ve_hinh():
    plt.rcParams.update({"font.size": 14})
    fig, ax = plt.subplots(figsize=(8, 5.6), dpi=160)
    X = np.array(SAU_DIEM)
    ax.scatter(X[:, 0], X[:, 1], s=220)
    for ten, p in zip("ABCDEF", SAU_DIEM):
        ax.annotate(ten, (p[0] + 0.18, p[1] - 0.1), fontsize=20)
    ax.set_title("Sáu điểm: mắt thấy hai nhóm")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 8)
    luu(fig, "m11_sau_diem.png")

    fig, ax = plt.subplots(figsize=(8, 5.6), dpi=160)
    ax.plot(range(1, 8), cac_inertia(ba_dam_diem()), "o-",
            linewidth=3)
    ax.set_title("Đường gãy khuỷu ở 3 cụm")
    ax.set_xlabel("Số cụm")
    ax.set_ylabel("Inertia (càng nhỏ càng chặt)")
    luu(fig, "m11_elbow.png")

    fig, axs = plt.subplots(1, 2, figsize=(10, 5), dpi=160,
                            sharey=True)
    K = np.array(KHACH)
    for ax, chuan, ten in zip(
            axs, [False, True], ["Chưa chuẩn hóa", "Đã chuẩn hóa"]):
        nhan = chia_khach(chuan)
        for cum, hinh in [(0, "o"), (1, "s")]:
            ax.scatter(K[nhan == cum, 0], K[nhan == cum, 1],
                       s=130, marker=hinh)
        ax.set_title(ten)
        ax.set_xlabel("Tuổi")
    axs[0].set_ylabel("Chi tiêu (nghìn đồng)")
    luu(fig, "m11_chuan_hoa.png")

    rfm = bang_rfm(doc_don_hang(), "2026-01-01")
    fig, ax = plt.subplots(figsize=(8, 5.6), dpi=160)
    X = StandardScaler().fit_transform(rfm)
    ax.plot(range(1, 9), cac_inertia(X, 8), "o-", linewidth=3)
    ax.set_title("120 khách: khuỷu quanh 3 cụm, không gắt")
    ax.set_xlabel("Số cụm")
    ax.set_ylabel("Inertia")
    luu(fig, "m11_rfm_elbow.png")

    bang = rfm.copy()
    bang["cum"] = phan_cum(rfm, 3)
    fig, ax = plt.subplots(figsize=(8, 5.6), dpi=160)
    for cum, hinh in [(0, "o"), (1, "s"), (2, "^")]:
        m = bang[bang["cum"] == cum]
        ax.scatter(m["so_ngay"], m["tong_tien"], s=70,
                   marker=hinh, label=f"Cụm {cum}")
    ax.set_title("Ba cụm khách nhìn theo hai cột")
    ax.set_xlabel("Số ngày từ lần mua cuối")
    ax.set_ylabel("Tổng tiền (nghìn đồng)")
    ax.legend()
    luu(fig, "m11_rfm_cum.png")


if __name__ == "__main__":
    for v in [1, 2, 3, 4]:
        print(v, kmeans_tay(SAU_DIEM, TAM_DAU, v))
    B = ba_dam_diem()
    print("inertia", [round(x, 1) for x in cac_inertia(B)])
    print("một lần", [inertia_mot_lan(B, s) for s in range(20)])
    print("chưa chuẩn", chia_khach(False))
    print("đã chuẩn  ", chia_khach(True))
    don = doc_don_hang()
    rfm = bang_rfm(don, "2026-01-01")
    print(rfm.shape)
    print(rfm.head(4))
    print(rfm.describe().round(1))
    X = StandardScaler().fit_transform(rfm)
    print("rfm inertia", [round(x) for x in cac_inertia(X, 8)])
    for k in [2, 3, 4]:
        print(k, "cụm\n", mo_ta_cum(rfm, k))
    for s in range(1, 5):
        a = KMeans(3, n_init=10, random_state=s).fit_predict(X)
        print("seed", s, np.bincount(a))
    ve_hinh()
