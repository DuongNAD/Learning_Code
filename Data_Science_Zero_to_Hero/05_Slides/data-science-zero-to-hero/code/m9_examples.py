"""Ví dụ Module 9: phân loại và đánh giá.

Dữ liệu data/khach_roi.csv là MÔ PHỎNG, không phải khách thật.
Chạy từ thư mục code:  python m9_examples.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, f1_score,
                             precision_score, recall_score)
from sklearn.model_selection import (cross_val_score,
                                     train_test_split)
from sklearn.tree import DecisionTreeClassifier, export_text

THU_MUC = Path(__file__).parent
COT = ["tuoi", "so_thang", "phi_thang", "so_goi_ho_tro"]

# Mười khách: 1 là đã rời đi, 0 là ở lại
THAT = [0, 1, 0, 0, 1, 0, 0, 0, 1, 0]
LUOI = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
DOAN = [0, 1, 0, 1, 0, 0, 0, 0, 1, 1]


# ----- Bài 9.1 ------------------------------------------
def dem_dung(that, doan):
    dung = 0
    for i in range(len(that)):
        if that[i] == doan[i]:
            dung = dung + 1
    return dung


def dem_bon_o(that, doan):
    bao_dung = 0
    bao_nham = 0
    bo_sot = 0
    yen_tam = 0
    for i in range(len(that)):
        if doan[i] == 1 and that[i] == 1:
            bao_dung = bao_dung + 1
        elif doan[i] == 1:
            bao_nham = bao_nham + 1
        elif that[i] == 1:
            bo_sot = bo_sot + 1
        else:
            yen_tam = yen_tam + 1
    return [bao_dung, bao_nham, bo_sot, yen_tam]


# ----- Dữ liệu dùng chung -------------------------------
def tai_du_lieu():
    bang = pd.read_csv(THU_MUC / "data" / "khach_roi.csv")
    bang = bang.dropna(subset=COT)
    X = bang[COT]
    y = bang["roi_bo"]
    return train_test_split(X, y, test_size=0.25,
                            random_state=42, stratify=y)


# ----- Bài 9.2 ------------------------------------------
def bao_theo_nguong(xac_suat, nguong):
    ket_qua = []
    for p in xac_suat:
        if p >= nguong:
            ket_qua.append(1)
        else:
            ket_qua.append(0)
    return ket_qua


def hoc_logistic():
    X_train, X_test, y_train, y_test = tai_du_lieu()
    mo_hinh = LogisticRegression(max_iter=1000)
    mo_hinh.fit(X_train, y_train)
    xac_suat = mo_hinh.predict_proba(X_test)[:, 1]
    return mo_hinh, X_test, y_test, xac_suat


def bang_nguong(y_test, xac_suat):
    hang = []
    for nguong in [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]:
        doan = (xac_suat >= nguong).astype(int)
        o = confusion_matrix(y_test, doan)
        hang.append({
            "nguong": nguong,
            "bao_nham": o[0, 1],
            "bo_sot": o[1, 0],
            "precision": precision_score(y_test, doan),
            "recall": recall_score(y_test, doan),
        })
    return pd.DataFrame(hang)


# ----- Bài 9.3 ------------------------------------------
def chia_phan(n, k):
    cac_luot = []
    for luot in range(k):
        hoc = []
        kiem = []
        for i in range(n):
            if i % k == luot:
                kiem.append(i)
            else:
                hoc.append(i)
        cac_luot.append({"hoc": hoc, "kiem": kiem})
    return cac_luot


def so_sanh_hai_mo_hinh(X_train, y_train):
    logistic = LogisticRegression(max_iter=1000)
    cay = DecisionTreeClassifier(max_depth=3, random_state=0)
    for mo_hinh in [logistic, cay]:
        for chi_so in ["precision", "recall", "f1"]:
            diem = cross_val_score(mo_hinh, X_train, y_train,
                                   cv=5, scoring=chi_so)
            print(chi_so, diem.round(2),
                  round(diem.mean(), 2), round(diem.std(), 2))


# ----- Hình cho slide -----------------------------------
def ve_bieu_do():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    hinh = THU_MUC / "hinh"
    plt.rcParams.update({"font.size": 18})

    z = np.linspace(-6, 6, 200)
    fig, ax = plt.subplots(figsize=(8, 6.4))
    ax.plot(z, 1 / (1 + np.exp(-z)), linewidth=4)
    ax.axhline(0.5, linestyle="--", color="gray")
    ax.set_title("Điểm càng cao, xác suất càng gần 1")
    ax.set_xlabel("Điểm của một khách")
    ax.set_ylabel("Xác suất rời đi (0 đến 1)")
    fig.tight_layout()
    fig.savefig(hinh / "m9_duong_s.png", dpi=130)

    mo_hinh, X_thu, y_thu, X_test, y_test = hoc_voi_de_thi_thu()
    b = bang_nguong(y_thu, mo_hinh.predict_proba(X_thu)[:, 1])
    fig, ax = plt.subplots(figsize=(8, 6.4))
    ax.plot(b["nguong"], b["precision"], "o-", linewidth=3,
            label="precision")
    ax.plot(b["nguong"], b["recall"], "s--", linewidth=3,
            label="recall")
    ax.set_title("Nâng ngưỡng: recall giảm,\nprecision thường tăng")
    ax.set_xlabel("Ngưỡng xác suất")
    ax.set_ylabel("Tỉ lệ (0 đến 1)")
    ax.set_ylim(0, 1.05)
    ax.legend()
    fig.tight_layout()
    fig.savefig(hinh / "m9_nguong.png", dpi=130)

    X_train, X_test, y_train, y_test = tai_du_lieu()
    sau = list(range(1, 16))
    train = []
    test = []
    for d in sau:
        cay = DecisionTreeClassifier(max_depth=d,
                                     random_state=0)
        cay.fit(X_train, y_train)
        train.append((cay.predict(X_train) == y_train).mean())
        test.append((cay.predict(X_test) == y_test).mean())
    fig, ax = plt.subplots(figsize=(8, 6.4))
    ax.plot(sau, train, "o-", linewidth=3, label="train")
    ax.plot(sau, test, "s--", linewidth=3, label="test")
    ax.set_title("Cây càng sâu: thuộc train, kém đi trên test")
    ax.set_xlabel("Độ sâu tối đa (max_depth)")
    ax.set_ylabel("Accuracy (0 đến 1)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(hinh / "m9_do_sau.png", dpi=130)


# ----- Phần chạy ----------------------------------------
def chay_9_1():
    print("lười đúng", dem_dung(THAT, LUOI))
    print("khác đúng", dem_dung(THAT, DOAN))
    print("bốn ô (lười)", dem_bon_o(THAT, LUOI))
    print("bốn ô (khác)", dem_bon_o(THAT, DOAN))
    print(confusion_matrix(THAT, DOAN))
    print(precision_score(THAT, DOAN))
    print(recall_score(THAT, DOAN))
    print(f1_score(THAT, DOAN))
    bang = pd.read_csv(THU_MUC / "data" / "khach_roi.csv")
    y = bang["roi_bo"]
    print(len(y), y.sum(), (y == 0).mean())


def hoc_voi_de_thi_thu():
    X_train, X_test, y_train, y_test = tai_du_lieu()
    # Cắt từ train: đề luyện và đề thi thử (validation)
    X_luyen, X_thu, y_luyen, y_thu = train_test_split(
        X_train, y_train, test_size=0.25,
        random_state=42, stratify=y_train)
    mo_hinh = LogisticRegression(max_iter=1000)
    mo_hinh.fit(X_luyen, y_luyen)
    return mo_hinh, X_thu, y_thu, X_test, y_test


def chay_9_2():
    mo_hinh, X_test, y_test, xac_suat = hoc_logistic()
    print(X_test.head(3))
    print(mo_hinh.predict_proba(X_test.head(3)).round(3))
    print(list(y_test.head(3)))
    print(len(y_test), y_test.sum())
    print(mo_hinh.coef_.round(3))

    # Chọn ngưỡng trên đề thi thử, KHÔNG nhìn test
    mo_hinh, X_thu, y_thu, X_test, y_test = hoc_voi_de_thi_thu()
    bang = bang_nguong(y_thu, mo_hinh.predict_proba(X_thu)[:, 1])
    print(len(y_thu), y_thu.sum())
    print(bang.round(2).to_string(index=False))
    bang["chi_phi"] = bang["bao_nham"] * 1 + bang["bo_sot"] * 5
    print(bang[["nguong", "chi_phi"]].to_string(index=False))
    nguong = bang.loc[bang["chi_phi"].idxmin(), "nguong"]

    # Đề thi thật: chấm MỘT lần, với ngưỡng đã chọn
    doan = mo_hinh.predict_proba(X_test)[:, 1] >= nguong
    print(nguong, confusion_matrix(y_test, doan))
    print(round(precision_score(y_test, doan), 2),
          round(recall_score(y_test, doan), 2))


def chay_9_3():
    X_train, X_test, y_train, y_test = tai_du_lieu()
    nho = DecisionTreeClassifier(max_depth=2, random_state=0)
    nho.fit(X_train, y_train)
    print(export_text(nho, feature_names=COT,
                      show_weights=True))
    for sau in [1, 2, 3, 4, 6, 10, None]:
        cay = DecisionTreeClassifier(max_depth=sau,
                                     random_state=0)
        cay.fit(X_train, y_train)
        dung_train = (cay.predict(X_train) == y_train).mean()
        dung_test = (cay.predict(X_test) == y_test).mean()
        print(sau, cay.get_depth(), round(dung_train, 3),
              round(dung_test, 3))
    for doan in chia_phan(10, 5):
        print(doan)
    so_sanh_hai_mo_hinh(X_train, y_train)
    # Recall thi thử đổi theo cách chia (không đụng test)
    for seed in range(10):
        chia = train_test_split(X_train, y_train, test_size=0.25,
                                random_state=seed, stratify=y_train)
        mo_hinh = LogisticRegression(max_iter=1000)
        mo_hinh.fit(chia[0], chia[2])
        doan = mo_hinh.predict(chia[1])
        print(seed, round(recall_score(chia[3], doan), 2))


if __name__ == "__main__":
    chay_9_1()
    chay_9_2()
    chay_9_3()
    ve_bieu_do()
