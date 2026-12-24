"""Vẽ mọi hình đề bài của Module 11 và chèn vào bai-11-1, 11-2 và bai-tap-m11.

Chạy: python de_bai_m11.py. Số trong hình được tính bằng cách chạy thật trên vài điểm ví dụ.
"""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from ve_de_bai import bang, chen, chu as man_hinh, day, gia, tu_dien, ve
from ve_ml import DAM, cap_nhat_so_tap, cham, chu, cot, mui, o, tong


def gon(v, n=2):
    v = round(float(v), n)
    return int(v) if v == int(v) else v


def chia(X, k):
    return KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(X)


# ---------------- "Thử ngay" và Bước 3 ----------------

# 11.1a: dời tâm
cum = np.array([[1, 4], [3, 2], [5, 6]])
moi = cum.mean(axis=0)
cu = (1, 1)
ve("tn-11-1a", [cham(cum.tolist(), [0, 0, 0], tam_cu=[cu], chu_diem=[f"({a}, {b})" for a, b in cum], rong=330,
                     tieu_de="sao xám: tâm cũ")],
   "dời tâm về giữa các điểm của cụm",
   [cham(cum.tolist(), [0, 0, 0], tam_cum=[moi], tam_cu=[cu], rong=300, tieu_de="sao vàng: tâm mới"),
    day([gon(moi[0]), gon(moi[1])], "tam_moi", to="xanh")], ("Ví dụ 3 điểm khác", "Cần ra"), doc=False)

# 11.1b: chuẩn hóa rồi chia 2 cụm
khach = np.array([[25, 100], [28, 900], [31, 500], [52, 150], [55, 850], [58, 450]])
X = StandardScaler().fit_transform(khach)
tho, sau = chia(khach, 2), chia(X, 2)
ve("tn-11-1b", [cham(khach.tolist(), list(tho), truc=("tuổi", "tiền"), rong=330, tieu_de="chưa chuẩn hóa")],
   "đưa hai cột về cùng cỡ, rồi chia 2 cụm",
   [cham(X.tolist(), list(sau), truc=("tuổi đã đổi", "tiền đã đổi"), rong=330, tieu_de="đã chuẩn hóa")],
   ("Ví dụ 6 khách khác", "Cần ra"), doc=False)

# 11.2a: gom đơn thành bảng khách
don = pd.DataFrame({"ma_kh": ["A", "B", "A", "B", "A"], "ngày": [3, 5, 12, 18, 19], "tien": [50, 200, 30, 100, 20]})
gom = don.groupby("ma_kh").agg(so_ngay=("ngày", "max"), so_don=("tien", "count"), tong_tien=("tien", "sum"))
gom["so_ngay"] = 20 - gom["so_ngay"]
ve("tn-11-2a-gom", [bang(list(don), don.values.tolist(), "5 đơn (hôm nay là ngày 20)")],
   "gom thành mỗi khách một dòng",
   [bang(["so_ngay", "so_don", "tong_tien"], gom.values.tolist(), "rfm", chi_so=list(gom.index), to_cot={0: "xanh", 1: "xanh", 2: "xanh"})],
   ("Ví dụ 2 khách", "Cần ra"))

# 11.2a: chuẩn hóa và chia 3 cụm
rfm = pd.DataFrame({"so_ngay": [5, 8, 40, 45, 170, 160], "so_don": [9, 8, 4, 5, 2, 1],
                    "tong_tien": [5000, 4500, 2000, 2300, 900, 700]})
nhan = chia(StandardScaler().fit_transform(rfm), 3)
ve("tn-11-2a", [bang(list(rfm), rfm.values.tolist(), "rfm: 6 khách")],
   "đưa ba cột về cùng cỡ rồi chia 3 cụm",
   [cham(rfm[["so_ngay", "tong_tien"]].values.tolist(), list(nhan), truc=("số ngày chưa mua", "tổng tiền"), rong=360, cao=270,
         tieu_de="mỗi màu một cụm")], ("Ví dụ 6 khách khác", "Cần ra"), doc=False)

# 11.2b: đếm khách của cụm ngủ quên và viết đề xuất
tb = pd.DataFrame({"so_ngay": [20, 150, 45]})
cum_kh = [0, 1, 2, 1, 0, 1, 2]
ngu = int(tb["so_ngay"].idxmax())
so_khach = int((pd.Series(cum_kh) == ngu).sum())
ve("tn-11-2b", [bang(["so_ngay"], tb.values.tolist(), "trung bình mỗi cụm", chi_so=["cụm 0", "cụm 1", "cụm 2"], to_hang={ngu: "vang"}),
                day(cum_kh, "cum của 7 khách", to={i: "vang" for i, c in enumerate(cum_kh) if c == ngu})],
   "đếm khách của cụm lâu chưa mua, rồi viết một việc nên làm",
   [gia(so_khach, "so_khach_ngu_quen", to="xanh"), man_hinh("de_xuat =\n  \"... làm gì, cho ai ...\"")],
   ("Ví dụ số khác", "Cần ra"), doc=False)

# ---------------- Năm bài tập của Module 11 ----------------
diem = np.array([[2, 1], [3, 4], [8, 2], [1, 6]])
tam = np.array([3, 2])
xa = np.linalg.norm(diem - tam, axis=1)
ve("bt-11-1", [cham(diem.tolist(), tam_cum=[tam], noi=[0] * 4, chu_diem=[f"số {i}" for i in range(4)], rong=360, cao=270,
                    ghi_duong=[f"{v:.1f}".replace(".", ",") for v in xa], tieu_de="sao vàng: tâm [3, 2]")],
   "tìm điểm nằm xa tâm nhất, trả về số thứ tự của nó",
   [gia(int(np.argmax(xa)), "trả về", to="xanh")], ("4 điểm, 1 tâm", "Cần ra"), doc=False)

diem = np.array([[1, 2], [1, 5], [6, 3], [9, 3]])
nhan = [0, 0, 1, 1]
tam = np.array([[1, 3], [7, 3]])
binh = ((diem - tam[nhan]) ** 2).sum(axis=1)
ve("bt-11-2", [cham(diem.tolist(), nhan, tam_cum=tam.tolist(), noi=nhan, ghi_duong=[str(int(v)) for v in binh], rong=380,
                    cao=270, tieu_de="trên đường: cách bình phương")],
   "cộng bình phương khoảng cách từ mỗi điểm tới tâm của cụm nó",
   [gia(int(binh.sum()), "inertia", to="xanh")], ("2 cụm, 2 tâm", "Cần ra"), doc=False)

nhan = [1, 2, 1, 1, 2, 0]
dem = pd.Series(nhan).value_counts(sort=False)
ve("bt-11-3", [day(nhan, "nhan: cụm của 6 điểm", to={i: ["xanh", "lam", "hong"][c] for i, c in enumerate(nhan)})],
   "đếm xem mỗi cụm có mấy điểm",
   [tu_dien({int(k): int(v) for k, v in dem.items()}, "dict: cụm -> số điểm", to="xanh")], ("Có gì", "Cần ra"))

kh = pd.DataFrame({"ma_kh": ["M1", "M2", "M3", "M4"], "so_ngay": [30, 90, 10, 45], "tong_tien": [500, 150, 900, 200]})
chon = (kh["so_ngay"] >= 30) & (kh["tong_tien"] >= 200)
ve("bt-11-4", [bang(list(kh), kh.values.tolist(), "khach", to_hang={i: "vang" if chon[i] else "xam" for i in range(4)}),
               man_hinh("lâu: từ 30 ngày\nchi nhiều: từ 200")],
   "lấy mã khách vừa lâu chưa mua vừa chi nhiều",
   [day(list(kh[chon]["ma_kh"]), "kết quả", to="xanh")], ("Có gì", "Cần ra: list mã"))

cac = [500, 260, 120, 105, 100]
giam = [(cac[i] - cac[i + 1]) / cac[i] for i in range(len(cac) - 1)]
dung = next(i + 1 for i, g in enumerate(giam) if g < 0.2)
ve("bt-11-5", [cot(cac, [f"{i} cụm" for i in range(1, 6)], vang=[dung - 1], rong=430,
                   ghi=[str(cac[0])] + [f"{v}\ngiảm {g:.0%}" for v, g in zip(cac[1:], giam)]),
               man_hinh("ti_le = 0.2 (20%)")],
   "đi từ trái, dừng khi thêm một cụm chỉ giảm dưới 20%",
   [gia(dung, "số cụm", to="xanh")], ("inertia từ 1 đến 5 cụm", "Cần ra"), doc=False)


# Bản đồ 5 bài
def v_xa(ax, x, y):
    for a, b, v in [(60, 90, False), (110, 50, False), (270, 20, True), (170, 96, False)]:
        ax.plot([x + 130, x + a], [y + 72, y + b], color="#94a3b8", lw=1.4)
        ax.scatter([x + a], [y + b], s=150 if v else 90, color=DAM["vang" if v else "lam"], zorder=3)
    ax.scatter([x + 130], [y + 72], s=200, marker="*", color="#0f172a", zorder=4)


def v_vuong(ax, x, y):
    for cx, m in [(80, "lam"), (232, "hong")]:
        for dx, dy in [(-44, -30), (40, -22), (-10, 42)]:
            ax.plot([x + cx, x + cx + dx], [y + 56, y + 56 + dy], color="#94a3b8", lw=1.4)
            ax.scatter([x + cx + dx], [y + 56 + dy], s=90, color=DAM[m], zorder=3)
        ax.scatter([x + cx], [y + 56], s=180, marker="*", color=DAM["vang"], zorder=4)


def v_dem(ax, x, y):
    for i, (t, m) in enumerate([("cụm 0: 1", "xanh"), ("cụm 1: 3", "lam"), ("cụm 2: 2", "hong")]):
        o(ax, x + 86, y + 4 + i * 38, 140, 34, t, m, 12)


def v_loc(ax, x, y):
    for i, (t, m) in enumerate([("lâu chưa mua", "lam"), ("chi nhiều", "hong")]):
        o(ax, x + 10 + i * 170, y + 16, 124, 40, t, m, 12)
    chu(ax, x + 156, y + 36, "VÀ", 14, True)
    mui(ax, x + 156, y + 62, x + 156, y + 82)
    o(ax, x + 76, y + 86, 160, 34, "gọi lại", "xanh", 12, True)


def v_khuyu(ax, x, y):
    ps = [(40, 8), (100, 70), (160, 100), (220, 107), (280, 112)]
    ax.plot([x + a for a, _ in ps], [y + b for _, b in ps], color=DAM["lam"], lw=2.4, marker="o")
    ax.scatter([x + 160], [y + 100], s=190, color=DAM["vang"], zorder=4)


tong("bt-11-tong", [("Điểm xa tâm nhất", "trả về số thứ tự"), ("Tính inertia", "tổng bình phương khoảng cách"),
                    ("Đếm theo cụm", "mỗi cụm mấy điểm"), ("Khách cần gọi lại", "hai điều kiện cùng đúng"),
                    ("Chọn số cụm", "chỗ gãy khuỷu")], [v_xa, v_vuong, v_dem, v_loc, v_khuyu])

# ---------------- Chèn vào notebook ----------------
chen("bai-11-1", "tam_moi = None", "tn-11-1a", "Ba điểm của một cụm, cần ra tâm mới ở giữa chúng",
     "Làm như hình, với **bốn điểm của cụm 1**.")
chen("bai-11-1", "nhan_khach = None", "tn-11-1b", "Trước khi chuẩn hóa cụm chia theo tiền, sau khi chuẩn hóa chia theo tuổi",
     "**Chuẩn hóa** bảng 12 khách rồi chia **2 cụm**.")
chen("bai-11-2", "lan_cuoi=(\"ngay\", \"max\"),\n    so_don", "tn-11-2a-gom", "Năm đơn hàng gom thành hai dòng khách")
chen("bai-11-2", "nhan = None", "tn-11-2a", "Bảng RFM sáu khách, cần ra ba cụm",
     "**Chuẩn hóa** ba cột của `rfm` rồi chia **3 cụm**.")
chen("bai-11-2", "so_khach_ngu_quen = None", "tn-11-2b", "Trung bình số ngày của ba cụm và nhãn cụm của bảy khách, cần ra số khách và một câu đề xuất",
     "Đếm khách của cụm **lâu chưa mua** và viết **một câu đề xuất**.")
cap_nhat_so_tap("bai-tap-m11")
print("xong Module 11")
