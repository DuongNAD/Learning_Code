"""Vẽ mọi hình đề bài của Module 10 và chèn vào bai-10-1, 10-2 và bai-tap-m10.

Chạy: python de_bai_m10.py. Số trong hình được tính bằng cách chạy thật trên vài hàng ví dụ.
"""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from ve_de_bai import DAY, bang, chen, chu as man_hinh, day, gia, tu_dien, ve
from ve_ml import DAM, bang_chuyen, cap_nhat_so_tap, chu, hai_lan, mui, o, tong

T = None  # ô trống


def gon(v):
    """Làm tròn 2 chữ số, ô trống giữ là trống."""
    if v is None or pd.isna(v):
        return T
    v = round(float(v), 2)
    return int(v) if v == int(v) else v


def cot1(ten_cot, gt, ten="", to=None):
    return bang([ten_cot], [[v if isinstance(v, str) else gon(v)] for v in gt], ten,
                to_o={(i, 0): m for i, m in (to or {}).items()})


def dien_tb(train, test):
    """Chạy trạm điền của scikit-learn: học ở train, đổi cả hai."""
    tram = SimpleImputer(strategy="mean")
    a = tram.fit_transform(np.array(train, float).reshape(-1, 1)).ravel()
    b = tram.transform(np.array(test, float).reshape(-1, 1)).ravel()
    return a, b


def chuan(train, test):
    tram = StandardScaler()
    a = tram.fit_transform(np.array(train, float).reshape(-1, 1)).ravel()
    b = tram.transform(np.array(test, float).reshape(-1, 1)).ravel()
    return a, b


NAN = np.nan

# ---------------- "Thử ngay" và Bước 3 ----------------

# 10.1a: chọn cột (bảng phòng tập, khác bảng trong sổ)
ve("tn-10-1a", [bang(["ma_hv", "so_buoi", "tuoi", "ngay_nghi", "da_nghi"],
                     [["H01", 12, 25, T, 0], ["H02", 3, 41, "05/03", 1], ["H03", 9, 33, T, 0]],
                     "muốn đoán trước ai sẽ nghỉ tập (da_nghi)", to_cot={0: "xam", 3: "xam", 4: "vang"})],
   "giữ cột đã biết vào lúc đoán và nói được gì về người đó",
   [day(["so_buoi", "tuoi"], "cột được dùng", to="xanh")], ("Ví dụ bảng khác", "Cần ra"), doc=False)

# 10.1b: dây chuyền ba trạm
train, test = [2, NAN, 4], [NAN, 5]
a, b = dien_tb(train, test)
sa, sb = chuan(a, b)
def hien(ds):
    return ["trống" if pd.isna(v) else gon(v) for v in ds]


ve("tn-10-1b", [day(hien(train), "train", to={1: "vang"}), day(hien(test), "test", to={0: "vang"}),
                bang_chuyen([("dien", "điền trung bình"), ("chuan", "chuẩn hóa"), ("mo_hinh", "đoán đi/ở")], rong=450,
                            vao="train: học rồi đổi    test: chỉ đổi")],
   "lắp ba trạm, học trên train, chấm trên test",
   [day(hien(sa), "train sau 2 trạm", to="xanh"), day(hien(sb), "test sau 2 trạm", to="xanh"),
    man_hinh("diem_cua_toi =\n  tỉ lệ đúng trên test")], ("Có gì", "Cần ra"), doc=False)

# 10.2a: one-hot với cột khác
mau = ["Xanh", "Cam"]
bo = OneHotEncoder(sparse_output=False).fit(pd.DataFrame({"mau": ["Cam", "Tím", "Xanh"]}))
hang = bo.transform(pd.DataFrame({"mau": mau})).astype(int).tolist()
ten_cot = [str(c) for c in bo.categories_[0]]
ve("tn-10-2a", [cot1("mau", mau), man_hinh("thứ tự cột: " + ", ".join(ten_cot))],
   "mỗi khách một hàng: số 1 ở đúng cột của mình, còn lại 0",
   [bang(ten_cot, hang, to_o={(i, j): "xanh" for i in range(2) for j in range(3) if hang[i][j]},
         chi_so=["hang_1", "hang_2"])], ("Ví dụ cột khác", "Cần ra"))

# 10.2b: hai làn và recall của hai dây chuyền (trên dữ liệu thật của bài)
df = pd.read_csv(DAY.parent / "data" / "khach_roi.csv")
COT_SO = ["tuoi", "so_thang", "phi_thang", "so_goi_ho_tro"]


def lan_so():
    return Pipeline([("dien", SimpleImputer(strategy="median")), ("chuan", StandardScaler())])


mot = Pipeline([("so", lan_so()), ("mo_hinh", LogisticRegression())])
hai = Pipeline([("xu_ly", ColumnTransformer([("so", lan_so(), COT_SO),
                                             ("chu", OneHotEncoder(handle_unknown="ignore"), ["hop_dong"])])),
                ("mo_hinh", LogisticRegression())])
r1 = cross_val_score(mot, df[COT_SO], df["roi_bo"], cv=5, scoring="recall").mean()
r2 = cross_val_score(hai, df[COT_SO + ["hop_dong"]], df["roi_bo"], cv=5, scoring="recall").mean()
lan = hai_lan(["điền", "chuẩn hóa"], ["one-hot 0/1"], "mô hình", rong=515, vao=("4 cột", "hop_dong"))
ve("tn-10-2b", [lan], "chấm hai dây chuyền bằng recall rồi so",
   [bang(["dây chuyền", "recall (làm tròn)"], [["chỉ làn số", f"{r1:.2f}".replace(".", ",")],
                                              ["đủ hai làn", f"{r2:.2f}".replace(".", ",")]], to_hang={1: "xanh"})],
   ("Có gì", "Cần ra"), doc=False)
ve("m10-hai-lan", [hai_lan(["điền trống", "chuẩn hóa"], ["one-hot 0/1"], rong=480, vao=("4 cột", "hop_dong"))],
   "ghép ngang hai làn thành một bảng số",
   [day(["4 cột số", "3 cột 0/1"], "7 cột", to="xanh")], ("Hai làn", "Ra"), doc=False)

# ---------------- Năm bài tập của Module 10 ----------------
train, test = [4, NAN, 8], [NAN, 50]
a, b = dien_tb(train, test)
ve("bt-10-1", [day(["trống" if pd.isna(v) else v for v in train], "train", to={1: "vang"}),
               day(["trống" if pd.isna(v) else v for v in test], "test", to={0: "vang"})],
   "điền mọi ô trống bằng trung bình của train; test không góp số",
   [day([gon(v) for v in a], "train đã điền", to={1: "xanh"}), day([gon(v) for v in b], "test đã điền", to={0: "xanh"})],
   ("Có gì", "Cần ra: hai list mới"), doc=False)

train, test = [1, 5, 9], [5, 13]
a, b = chuan(train, test)
ve("bt-10-2", [cot1("train", train), cot1("test", test)],
   "đổi mỗi số thành: cách trung bình train mấy lần độ lệch train",
   [man_hinh(f"train: trung bình {gon(np.mean(train))}, độ lệch {gon(np.std(train))}"),
    cot1("train ra", a, to={i: "xanh" for i in range(3)}), cot1("test ra", b, to={i: "xanh" for i in range(2)})],
   ("Có gì", "Cần ra (làm tròn)"), doc=False)

ve("bt-10-3", [bang(["công cụ rời"], [["chuẩn hóa"], ["mô hình đoán"], ["điền trung bình"]])],
   "xếp đúng thứ tự, đặt đúng tên, chưa cho học gì",
   [bang_chuyen([("dien", "điền trung bình"), ("chuan", "chuẩn hóa"), ("mo_hinh", "đoán")], rong=480,
                ra="một Pipeline chưa fit")], ("Có gì", "Cần ra"), doc=False)

train, test = ["đỏ", "xanh"], ["xanh", "tím", "đỏ", "tím", "vàng"]
la = [v for v in pd.unique(pd.Series(test)) if v not in set(train)]
ve("bt-10-4", [day(train, "train (đã biết)", to="lam"),
               day(test, "test", to={i: "vang" if v in la else "xam" for i, v in enumerate(test)})],
   "ghi các nhãn train chưa có, mỗi nhãn một lần, theo thứ tự gặp",
   [day([str(v) for v in la], "kết quả", to="xanh")], ("Có gì", "Cần ra: list"))

b = pd.DataFrame({"gia": [10, 20, 30], "mau": ["Đỏ", "Xanh", "Đỏ"]})
so = StandardScaler().fit_transform(b[["gia"]])
ma = OneHotEncoder(sparse_output=False, handle_unknown="ignore").fit(b[["mau"]])
ra = np.hstack([so, ma.transform(b[["mau"]])])
la_hang = ma.transform(pd.DataFrame({"mau": ["Tím"]}))[0]
ve("bt-10-5", [bang(["gia", "mau"], b.values.tolist(), "cot_so = [gia], cot_chu = [mau]"),
               hai_lan(["chuẩn hóa"], ["one-hot"], rong=420, vao=("gia", "mau"))],
   "tạo bộ hai làn, chưa cho học; nhãn lạ thành toàn 0",
   [bang(["gia", "Đỏ", "Xanh"], [[gon(v) for v in h] for h in ra], "sau khi fit_transform", to_cot={0: "lam", 1: "hong", 2: "hong"}),
    man_hinh(f"khách màu Tím: phần màu = {[int(v) for v in la_hang]}")], ("Có gì", "Cần ra"), doc=False)


# Bản đồ 5 bài
def v_dien(ax, x, y):
    for i, (t, m) in enumerate([("4", "trang"), ("trống", "vang"), ("8", "trang")]):
        o(ax, x + 40, y + 4 + i * 36, 80, 32, t, m, 12)
    mui(ax, x + 135, y + 56, x + 175, y + 56)
    for i, (t, m) in enumerate([("4", "trang"), ("6", "xanh"), ("8", "trang")]):
        o(ax, x + 190, y + 4 + i * 36, 80, 32, t, m, 12)


def v_thuoc(ax, x, y):
    ax.plot([x + 20, x + 292], [y + 56, y + 56], color="#64748b", lw=2)
    for p, t in [(40, "-1"), (156, "0"), (272, "1")]:
        ax.plot([x + p, x + p], [y + 46, y + 66], color="#64748b", lw=2)
        chu(ax, x + p, y + 86, t, 12)
    chu(ax, x + 156, y + 24, "trung bình train nằm ở 0", 11)


def v_tram(ax, x, y):
    for i, t in enumerate(["dien", "chuan", "mo_hinh"]):
        o(ax, x + 4 + i * 108, y + 30, 88, 50, t, "lam", 12, True)
        if i < 2:
            mui(ax, x + 94 + i * 108, y + 55, x + 111 + i * 108, y + 55)


def v_nhan(ax, x, y):
    for i, (t, m) in enumerate([("đỏ", "xam"), ("tím", "vang"), ("xanh", "xam"), ("vàng", "vang")]):
        o(ax, x + 12 + i * 74, y + 36, 66, 40, t, m, 12)
    chu(ax, x + 156, y + 100, "cái nào train chưa có?", 11)


def v_lan(ax, x, y):
    for i, (t, m) in enumerate([("LÀN SỐ: chuẩn hóa", "lam"), ("LÀN CHỮ: one-hot", "hong")]):
        o(ax, x + 20, y + 14 + i * 56, 210, 42, t, m, 12, True)
        mui(ax, x + 234, y + 35 + i * 56, x + 272, y + 62 + (i * 2 - 1) * 6)
    o(ax, x + 276, y + 42, 34, 44, "", "xanh")


tong("bt-10-tong", [("Điền ô trống", "bằng số của train"), ("Chuẩn hóa", "bằng số của train"),
                    ("Lắp dây chuyền", "ba trạm, chưa học"), ("Nhãn chưa gặp", "có ở test, không ở train"),
                    ("Hai làn", "cột số và cột chữ")], [v_dien, v_thuoc, v_tram, v_nhan, v_lan])

# ---------------- Chèn vào notebook ----------------
chen("bai-10-1", "cot_duoc_dung = None", "tn-10-1a", "Bảng phòng tập với cột mã, cột lộ đáp án bị tô xám, cần ra các cột được dùng",
     "Làm như hình, nhưng với **bảng khách** của bài này.")
chen("bai-10-1", "day_cua_toi = None", "tn-10-1b", "Dây chuyền ba trạm: điền trung bình, chuẩn hóa, mô hình",
     "Lắp **ba trạm** `dien`, `chuan`, `mo_hinh`, cho học trên train và chấm trên test.")
chen("bai-10-2", "hang_2 = None", "tn-10-2a", "Cột màu đổi thành ba cột 0 và 1, mỗi hàng một số 1",
     "Viết **hai hàng 0/1** cho hai khách.")
chen("bai-10-2", "diem_day_du = ____(", "m10-hai-lan", "Hai làn: cột số được điền và chuẩn hóa, cột chữ được one-hot, rồi ghép ngang",
     "Ô dưới đây dựng đúng hình này: làn số trước, rồi thêm làn chữ.")
chen("bai-10-2", "recall_day_du = None", "tn-10-2b", "Hai dây chuyền được chấm bằng recall, dây chuyền đủ hai làn cao hơn",
     "So **recall** của hai dây chuyền.")
cap_nhat_so_tap("bai-tap-m10")
print("xong Module 10")
