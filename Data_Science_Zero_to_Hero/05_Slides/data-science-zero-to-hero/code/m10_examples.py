"""Ví dụ Module 10: rò rỉ dữ liệu, Pipeline, ColumnTransformer.

Dữ liệu: data/khach_roi.csv, 1000 thuê bao MÔ PHỎNG
(sinh bằng data/tao_khach_roi.py), phi_thang: nghìn đồng.
Chạy: python m10_examples.py  (ảnh lưu vào thư mục hinh/)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

THU_MUC = Path(__file__).parent
HINH = THU_MUC / "hinh"
df = pd.read_csv(THU_MUC / "data" / "khach_roi.csv")

COT_SO = ["tuoi", "so_thang", "phi_thang", "so_goi_ho_tro"]
COT_CHU = ["hop_dong"]


# ---------- Bài 10.1: rò rỉ lộ liễu ----------

def diem_hai_cot(them_cot_ro_ri):
    """Đoán roi_bo bằng so_thang, so_goi_ho_tro.
    them_cot_ro_ri=True thì thêm cột suy ra từ ngay_huy."""
    bang = df[["so_thang", "so_goi_ho_tro"]].copy()
    if them_cot_ro_ri:
        bang["co_huy"] = df["ngay_huy"].notna() * 1
    X_train, X_test, y_train, y_test = train_test_split(
        bang, df["roi_bo"], test_size=0.25, random_state=42,
        stratify=df["roi_bo"])
    mo_hinh = LogisticRegression()
    mo_hinh.fit(X_train, y_train)
    du_doan = mo_hinh.predict(X_test)
    return (accuracy_score(y_test, du_doan),
            recall_score(y_test, du_doan))


# ---------- Bài 10.1: rò rỉ thầm lặng ----------

def trung_binh_hai_cach(ds, so_train):
    """So trung bình tính trên cả ds với trung bình chỉ
    trên so_train số đầu (phần train)."""
    tong = 0
    tong_train = 0
    vi_tri = 0
    for x in ds:
        tong = tong + x
        if vi_tri < so_train:
            tong_train = tong_train + x
        vi_tri = vi_tri + 1
    return tong / len(ds), tong_train / so_train


# ---------- Bài 10.1: làm đúng thứ tự ----------

def chia_cot_so():
    """Chia train/test trên bốn cột số (còn ô trống)."""
    return train_test_split(
        df[COT_SO], df["roi_bo"], test_size=0.25,
        random_state=42, stratify=df["roi_bo"])


def lam_bang_tay():
    """Điền, chuẩn hóa, rồi học: fit chỉ trên train."""
    X_train, X_test, y_train, y_test = chia_cot_so()
    dien = SimpleImputer(strategy="median")
    chuan = StandardScaler()
    mo_hinh = LogisticRegression()
    A = dien.fit_transform(X_train)
    A = chuan.fit_transform(A)
    mo_hinh.fit(A, y_train)
    B = dien.transform(X_test)
    B = chuan.transform(B)
    return accuracy_score(y_test, mo_hinh.predict(B))


def day_chuyen_so():
    """Cùng ba việc đó, gói trong một Pipeline."""
    return Pipeline([
        ("dien", SimpleImputer(strategy="median")),
        ("chuan", StandardScaler()),
        ("mo_hinh", LogisticRegression()),
    ])


def fit_nham_ca_bang():
    """SAI CÓ CHỦ Ý: điền và chuẩn hóa trên cả bảng."""
    dien = SimpleImputer(strategy="median")
    chuan = StandardScaler()
    X = chuan.fit_transform(dien.fit_transform(df[COT_SO]))
    X_train, X_test, y_train, y_test = train_test_split(
        X, df["roi_bo"], test_size=0.25, random_state=42,
        stratify=df["roi_bo"])
    mo_hinh = LogisticRegression()
    mo_hinh.fit(X_train, y_train)
    return accuracy_score(y_test, mo_hinh.predict(X_test))


# ---------- Bài 10.2: cột chữ ----------

def bang_one_hot(nhan, cac_loai):
    """Mỗi nhãn thành một hàng 0/1, mỗi loại một cột."""
    bang = []
    for n in nhan:
        hang = []
        for loai in cac_loai:
            if n == loai:
                hang.append(1)
            else:
                hang.append(0)
        bang.append(hang)
    return bang


def day_chuyen_day_du():
    """Hai làn: cột số và cột chữ, rồi mô hình."""
    lan_so = Pipeline([
        ("dien", SimpleImputer(strategy="median")),
        ("chuan", StandardScaler()),
    ])
    hai_lan = ColumnTransformer([
        ("so", lan_so, COT_SO),
        ("chu", OneHotEncoder(handle_unknown="ignore"),
         COT_CHU),
    ])
    return Pipeline([
        ("xu_ly", hai_lan),
        ("mo_hinh", LogisticRegression()),
    ])


def cham_cv(day_chuyen, cac_cot, chi_so="accuracy"):
    """Chấm cả dây chuyền bằng 5 lượt k-fold."""
    return cross_val_score(
        day_chuyen, df[cac_cot], df["roi_bo"],
        cv=5, scoring=chi_so)


def ve_ro_ri():
    sach = diem_hai_cot(False)
    ro = diem_hai_cot(True)
    plt.rcParams.update({"font.size": 14})
    fig, ax = plt.subplots(figsize=(8, 5.6), dpi=160)
    ten = ["Accuracy", "Recall"]
    ax.bar([0, 1], sach, width=0.38, label="Không rò rỉ")
    ax.bar([0.4, 1.4], ro, width=0.38, label="Có cột từ ngay_huy")
    ax.set_xticks([0.2, 1.2], ten)
    ax.set_ylim(0, 1.15)
    for i in range(2):
        ax.text(i, sach[i] + 0.02, f"{sach[i]:.2f}", ha="center")
        ax.text(i + 0.4, ro[i] + 0.02, f"{ro[i]:.2f}", ha="center")
    ax.set_title("Nhìn trộm đáp án: điểm đẹp bất thường")
    ax.set_ylabel("Điểm trên test (từ 0 đến 1)")
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(HINH / "m10_ro_ri.png")
    plt.close(fig)


if __name__ == "__main__":
    print("Không rò rỉ :", diem_hai_cot(False))
    print("Có rò rỉ    :", diem_hai_cot(True))
    print("Trung bình  :", trung_binh_hai_cach(
        [10, 20, 30, 40, 100, 220], 4))
    X_train, X_test, y_train, y_test = chia_cot_so()
    print("train/test", X_train.shape, X_test.shape)
    print("ô trống train", X_train.isna().sum().to_dict())
    d = SimpleImputer(strategy="median").fit(X_train)
    print("median train", d.statistics_)
    print("median cả bảng", df[COT_SO].median().values)
    s = StandardScaler().fit(d.transform(X_train))
    print("mean train", s.mean_.round(3))
    print("std train", s.scale_.round(3))
    s2 = StandardScaler().fit(SimpleImputer(
        strategy="median").fit_transform(df[COT_SO]))
    print("mean cả bảng", s2.mean_.round(3))
    print("std cả bảng", s2.scale_.round(3))
    pipe = day_chuyen_so()
    pipe.fit(X_train, y_train)
    print("bằng tay", lam_bang_tay())
    print("pipeline", accuracy_score(y_test, pipe.predict(X_test)))
    print("fit nhầm", fit_nham_ca_bang())
    print("recall pipeline",
          recall_score(y_test, pipe.predict(X_test)))
    print("đoán toàn ở lại", 1 - y_test.mean())
    for cot, ten, dc in [
            (COT_SO, "chỉ số", day_chuyen_so()),
            (COT_SO + COT_CHU, "đầy đủ", day_chuyen_day_du())]:
        for chi_so in ["accuracy", "recall", "precision", "f1"]:
            diem = cham_cv(dc, cot, chi_so)
            print(ten, chi_so, diem.round(3), round(diem.mean(), 3))
    print(bang_one_hot(["Một năm", "Theo tháng"],
                       ["Hai năm", "Một năm", "Theo tháng"]))
    ct = day_chuyen_day_du()
    ct.fit(df[COT_SO + COT_CHU], df["roi_bo"])
    moi = pd.DataFrame({"tuoi": [30], "so_thang": [3],
                        "phi_thang": [200], "so_goi_ho_tro": [2],
                        "hop_dong": ["Ba năm"]})
    print("Ba năm", ct.predict_proba(moi).round(3))
    print(ct.named_steps["xu_ly"].get_feature_names_out())
    print("học", ct.named_steps["mo_hinh"].coef_.round(2))
    try:
        LogisticRegression().fit(df[["so_thang", "hop_dong"]],
                                 df["roi_bo"])
    except ValueError as loi:
        print("ValueError:", loi)
    try:
        OneHotEncoder().fit(df[["hop_dong"]]).transform(
            pd.DataFrame({"hop_dong": ["Ba năm"]}))
    except ValueError as loi:
        print("ValueError:", loi)
    ve_ro_ri()
