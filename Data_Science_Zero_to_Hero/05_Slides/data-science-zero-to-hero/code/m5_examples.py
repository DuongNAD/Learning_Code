"""Ví dụ Module 5: thống kê mô tả, khoảng tin cậy và p-value.

Dữ liệu: data/ban_hang.csv, bán hàng MÔ PHỎNG năm 2025
(sinh bằng data/tao_ban_hang.py), đơn giá: nghìn đồng.
Chạy: python m5_examples.py  (ảnh lưu vào thư mục hinh/)
"""
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

THU_MUC = Path(__file__).parent
HINH = THU_MUC / "hinh"
df = pd.read_csv(THU_MUC / "data" / "ban_hang.csv")
df["doanh_thu"] = df["so_luong"] * df["don_gia"]


# ---------- Bài 9: mô tả dữ liệu ----------

def do_lech_chuan_tay(ds):
    """Độ lệch chuẩn từng bước, chia cho n (như np.std)."""
    tb = sum(ds) / len(ds)
    binh_phuong = []
    for x in ds:
        lech = x - tb
        binh_phuong.append(lech ** 2)
    phuong_sai = sum(binh_phuong) / len(ds)
    return math.sqrt(phuong_sai)


def tung_xu(so_lan, seed):
    """Tung xu so_lan lần, ghi tỉ lệ ngửa sau mỗi lần."""
    rng = np.random.default_rng(seed)
    so_ngua = 0
    ti_le = []
    for lan in range(1, so_lan + 1):
        mat = int(rng.integers(0, 2))  # 1: ngửa, 0: sấp
        so_ngua = so_ngua + mat
        ti_le.append(so_ngua / lan)
    return ti_le


def vi_sao_chia_n_tru_1(so_lan=10000, n=5, seed=0):
    """Tổng thể có phương sai 100. Lấy nhiều mẫu n phần tử:
    trung bình các phương sai mẫu là bao nhiêu?"""
    rng = np.random.default_rng(seed)
    chia_n = []
    chia_n_tru_1 = []
    for _ in range(so_lan):
        mau = rng.normal(50, 10, n)
        chia_n.append(mau.var(ddof=0))
        chia_n_tru_1.append(mau.var(ddof=1))
    return np.mean(chia_n), np.mean(chia_n_tru_1)


# ---------- Bài 10: khoảng tin cậy và p-value ----------

def trung_binh_mau(cot, n, so_lan, seed):
    """Rút so_lan mẫu n đơn; trả về các trung bình mẫu."""
    rng = np.random.default_rng(seed)
    cac_tb = []
    for _ in range(so_lan):
        mau = rng.choice(cot, size=n, replace=False)
        cac_tb.append(mau.mean())
    return np.array(cac_tb)


def khoang_tin_cay(cot):
    """Khoảng tin cậy 95% cho trung bình, khi n đủ lớn."""
    tb = cot.mean()
    sai_so = cot.std() / math.sqrt(len(cot))
    return tb - 1.96 * sai_so, tb + 1.96 * sai_so


def chenh_khi_xao(a, b, so_lan, seed):
    """Thế giới H0: xáo nhãn, ghi chênh lệch mỗi lần."""
    rng = np.random.default_rng(seed)
    gop = np.concatenate([a, b])
    cac_chenh = []
    for _ in range(so_lan):
        xao = rng.permutation(gop)
        chenh = xao[:len(a)].mean() - xao[len(a):].mean()
        cac_chenh.append(float(chenh))
    return cac_chenh


def p_hoan_vi(a, b, so_lan=2000, seed=0):
    """p-value hai phía: tỉ lệ lần xáo cho chênh lệch
    ít nhất cũng cực đoan như chênh lệch quan sát."""
    quan_sat = a.mean() - b.mean()
    cac_chenh = np.array(chenh_khi_xao(a, b, so_lan, seed))
    return float(np.mean(np.abs(cac_chenh) >= abs(quan_sat)))


def kiem_dinh_t(a, b):
    """Kiểm định t Welch; p hai phía xấp xỉ bằng phân phối
    chuẩn (đủ tốt khi mỗi nhóm có vài chục quan sát)."""
    sai_so = math.sqrt(a.var(ddof=1) / len(a)
                       + b.var(ddof=1) / len(b))
    t = (a.mean() - b.mean()) / sai_so
    p = math.erfc(abs(t) / math.sqrt(2))
    return t, p


def hieu_ung_nho(seed=3):
    """Hai nhóm rất lớn, trung bình chênh rất ít."""
    rng = np.random.default_rng(seed)
    a = rng.normal(503, 300, 200_000)
    b = rng.normal(500, 300, 200_000)
    return a.mean() - b.mean(), kiem_dinh_t(a, b)[1]


# ---------- Hình cho slide ----------

def ve_tb_trung_vi(bang, ax):
    """Histogram doanh thu, vạch trung bình và trung vị."""
    dt = bang["doanh_thu"]
    ax.hist(dt, bins=30, color="#94a3b8")
    ax.axvline(dt.mean(), color="#dc2626", linewidth=2.5,
               label=f"Trung bình {dt.mean():.0f}")
    ax.axvline(dt.median(), color="#2563eb", linewidth=2.5,
               linestyle="--", label=f"Trung vị {dt.median():.0f}")
    ax.legend()
    ax.set_title("Đuôi phải dài kéo trung bình lên trên trung vị")
    ax.set_xlabel("Doanh thu một đơn (nghìn đồng)")
    ax.set_ylabel("Số đơn")
    return ax


def ve_tung_xu(ax):
    """Tỉ lệ ngửa sau 1 đến 1000 lần tung."""
    ti_le = tung_xu(1000, seed=7)
    ax.plot(range(1, 1001), ti_le)
    ax.axhline(0.5, color="#dc2626", linestyle="--")
    ax.set_xscale("log")
    ax.set_title("Tung càng nhiều, tỉ lệ ngửa càng sát 0,5")
    ax.set_xlabel("Số lần tung (thang log)")
    ax.set_ylabel("Tỉ lệ mặt ngửa")
    return ax


def ve_tb_mau(bang):
    """Doanh thu từng đơn so với trung bình của mẫu 30 đơn."""
    dt = bang["doanh_thu"]
    cac_tb = trung_binh_mau(dt, n=30, so_lan=1000, seed=1)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.5), sharex=True)
    axs[0].hist(dt, bins=30, color="#94a3b8")
    axs[0].set_title("656 đơn: lệch phải, trải rộng")
    axs[1].hist(cac_tb, bins=30, color="#2563eb")
    axs[1].set_title("1000 trung bình mẫu 30 đơn: hẹp, gần đối xứng")
    for ax in axs:
        ax.axvline(dt.mean(), color="#dc2626", linewidth=2)
        ax.set_xlabel("Doanh thu (nghìn đồng)")
    axs[0].set_ylabel("Số đơn")
    axs[1].set_ylabel("Số mẫu")
    return fig


def ve_khoang_lap(bang, ax, so_khoang=40, n=30, seed=4):
    """Coi 656 đơn là tổng thể: rút mẫu, vẽ khoảng tin cậy."""
    dt = bang["doanh_thu"]
    that = dt.mean()
    rng = np.random.default_rng(seed)
    so_truot = 0
    for i in range(so_khoang):
        mau = pd.Series(rng.choice(dt, size=n, replace=False))
        thap, cao = khoang_tin_cay(mau)
        trung = thap <= that <= cao
        so_truot = so_truot + (not trung)
        mau_ve = "#2563eb" if trung else "#dc2626"
        ax.plot([thap, cao], [i, i], color=mau_ve, linewidth=2.5)
        ax.plot(mau.mean(), i, "o", color=mau_ve, markersize=4)
    ax.axvline(that, color="black", linestyle="--")
    ax.set_title(f"{so_khoang - so_truot}/{so_khoang} khoảng chứa "
                 f"trung bình thật {that:.0f}")
    ax.set_xlabel("Doanh thu trung bình (nghìn đồng)")
    ax.set_ylabel("Lần lấy mẫu")
    return ax


def ve_h0(a, b, ax, so_lan=2000):
    """Phân phối chênh lệch khi xáo nhãn, và chênh lệch thật."""
    quan_sat = a.mean() - b.mean()
    cac_chenh = chenh_khi_xao(a, b, so_lan, seed=0)
    ax.hist(cac_chenh, bins=40, color="#94a3b8")
    ax.axvline(quan_sat, color="#dc2626", linewidth=2.5)
    ax.axvline(-quan_sat, color="#dc2626", linewidth=2.5,
               linestyle="--")
    p = p_hoan_vi(a, b, so_lan, seed=0)
    ax.set_title(f"Chênh lệch thật {quan_sat:.0f}: p = {p:.2f}")
    ax.set_xlabel("Chênh lệch trung bình khi xáo nhãn (nghìn đồng)")
    ax.set_ylabel("Số lần xáo")
    return ax


if __name__ == "__main__":
    HINH.mkdir(exist_ok=True)
    thang = df["ngay"].str[5:7].astype(int)
    sale = df[thang >= 11]["doanh_thu"]
    khac = df[thang < 11]["doanh_thu"]
    hinh_don = {"tb_trung_vi": lambda ax: ve_tb_trung_vi(df, ax),
                "tung_xu": ve_tung_xu,
                "khoang_lap": lambda ax: ve_khoang_lap(df, ax),
                "h0_sale": lambda ax: ve_h0(sale, khac, ax)}
    for ten, ham in hinh_don.items():
        fig, ax = plt.subplots(figsize=(7, 4.5))
        ham(ax)
        fig.savefig(HINH / f"{ten}.png", dpi=150, bbox_inches="tight")
        plt.close(fig)
    ve_tb_mau(df).savefig(HINH / "tb_mau.png", dpi=150,
                          bbox_inches="tight")

    print(do_lech_chuan_tay([3, 5, 4, 8, 5]))
    print(np.std([3, 5, 4, 8, 5]), np.std([3, 5, 4, 8, 5], ddof=1))
    dt = df["doanh_thu"]
    print(f"{dt.mean():.1f} {dt.median():.1f} {dt.std():.1f}")
    v_n, v_n_1 = vi_sao_chia_n_tru_1()
    print(f"chia n: {v_n:.1f}, chia n-1: {v_n_1:.1f}")
    thap, cao = khoang_tin_cay(dt)
    print(f"Khoảng tin cậy 95%: [{thap:.1f}; {cao:.1f}]")
    print(len(sale), len(khac), f"{sale.mean() - khac.mean():.1f}")
    t, p = kiem_dinh_t(sale, khac)
    print(f"p hoán vị {p_hoan_vi(sale, khac):.3f}, t {t:.2f}, p {p:.3f}")
    dien_tu = df[df["danh_muc"] == "Điện tử"]["doanh_thu"]
    thoi_trang = df[df["danh_muc"] == "Thời trang"]["doanh_thu"]
    t, p = kiem_dinh_t(dien_tu, thoi_trang)
    print(f"p hoán vị {p_hoan_vi(dien_tu, thoi_trang):.3f}, "
          f"t {t:.2f}, p {p:.1e}")
    chenh, p = hieu_ung_nho()
    print(f"chênh {chenh:.1f}, p {p:.3f}")
