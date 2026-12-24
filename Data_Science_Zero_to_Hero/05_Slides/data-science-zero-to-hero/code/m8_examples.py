"""Code mẫu Module 8: hồi quy và train/test.

Dữ liệu: data/nha_dat.csv, 400 căn nhà MÔ PHỎNG (không phải giá
thật). Đơn vị: diện tích m2, giá triệu đồng.
Bài 8.1 chỉ dùng Python thuần. Bài 8.2, 8.3 cần scikit-learn.
Chạy: python m8_examples.py
"""
from pathlib import Path

# Bài 8.1: 5 căn nhà, số làm tròn để tính nhẩm (tự soạn)
DIEN_TICH = [40, 55, 70, 85, 100]       # m2
GIA = [1700, 2200, 2800, 3200, 3900]    # triệu đồng


def doan_gia(a, b, dien_tich):
    """Đường thẳng: giá đoán = a * diện tích + b."""
    return a * dien_tich + b


def mae_cua_duong(a, b, ds_x, ds_y):
    """MAE: trung bình độ lệch giữa giá đoán và giá thật."""
    tong = 0
    for i in range(len(ds_x)):
        doan = doan_gia(a, b, ds_x[i])
        sai_so = doan - ds_y[i]
        tong = tong + abs(sai_so)
    return tong / len(ds_x)


def tim_do_doc(cac_a, b, ds_x, ds_y):
    """Thử từng độ dốc a, giữ lại cái có MAE nhỏ nhất."""
    a_tot = cac_a[0]
    mae_tot = mae_cua_duong(a_tot, b, ds_x, ds_y)
    for a in cac_a:
        mae = mae_cua_duong(a, b, ds_x, ds_y)
        if mae < mae_tot:
            a_tot = a
            mae_tot = mae
    return {"a": a_tot, "mae": mae_tot}


# Bài 8.2: mô phỏng bằng Python việc chia train và test
def chia_de(ds, vi_tri_test):
    """Vị trí nằm trong vi_tri_test thì cất làm đề thi."""
    train = []
    test = []
    for i in range(len(ds)):
        if i in vi_tri_test:
            test.append(ds[i])
        else:
            train.append(ds[i])
    return {"train": train, "test": test}


# Bài 8.2: scikit-learn làm thay phần tìm đường
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

DUONG_DAN = Path(__file__).parent / "data" / "nha_dat.csv"


def hoc_gia_nha():
    bang = pd.read_csv(DUONG_DAN)
    X = bang[["dien_tich"]]     # 2 lớp ngoặc: X là bảng
    y = bang["gia"]             # 1 lớp ngoặc: y là 1 cột
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)
    mo_hinh = LinearRegression()
    mo_hinh.fit(X_train, y_train)
    doan = mo_hinh.predict(X_test)
    a = mo_hinh.coef_[0]
    b = mo_hinh.intercept_
    print(f"Số hàng: {len(X_train)} học, {len(X_test)} thi")
    print(f"a = {a:.1f}, b = {b:.1f}")
    mae_mo_hinh = mean_absolute_error(y_test, doan)
    tb = y_train.mean()
    doan_bua = [tb] * len(y_test)
    mae_baseline = mean_absolute_error(y_test, doan_bua)
    print(f"MAE mô hình : {mae_mo_hinh:.0f}")
    print(f"MAE baseline: {mae_baseline:.0f}")


# Bài 8.3: mô hình "học vẹt" viết bằng Python thuần
def mae_hoc_vet(so_nho, ds_x, ds_y, mac_dinh):
    """Gặp diện tích đã nhớ thì đọc lại, lạ thì đoán mac_dinh."""
    tong = 0
    for i in range(len(ds_x)):
        if ds_x[i] in so_nho:
            doan = so_nho[ds_x[i]]
        else:
            doan = mac_dinh
        tong = tong + abs(doan - ds_y[i])
    return tong / len(ds_x)


def thi_hoc_vet():
    so_nho = {40: 1700, 55: 2200, 70: 2800}
    loi_train = mae_hoc_vet(so_nho, [40, 55, 70],
                            [1700, 2200, 2800], 2200)
    loi_test = mae_hoc_vet(so_nho, [60, 90],
                           [2400, 3500], 2200)
    return {"train": loi_train, "test": loi_test}


# Bài 8.3: đường thẳng và đường cong nhiều khúc
import numpy as np


def lay_it_nha():
    """10 nhà để học; nhà còn lại trong cùng khoảng để thi."""
    bang = pd.read_csv(DUONG_DAN)
    hoc = bang.sample(10, random_state=6)
    con_lai = bang.drop(hoc.index)
    nho = hoc["dien_tich"].min()
    lon = hoc["dien_tich"].max()
    thi = con_lai[con_lai["dien_tich"] >= nho]
    thi = thi[thi["dien_tich"] <= lon]
    return {"hoc": hoc, "thi": thi}


def so_sanh_bac():
    du_lieu = lay_it_nha()
    hoc = du_lieu["hoc"]
    thi = du_lieu["thi"]
    x_hoc = hoc["dien_tich"] / 100   # thu nhỏ cho dễ tính
    x_thi = thi["dien_tich"] / 100
    for bac in [1, 3, 9]:
        he_so = np.polyfit(x_hoc, hoc["gia"], bac)
        loi_hoc = mean_absolute_error(
            hoc["gia"], np.polyval(he_so, x_hoc))
        loi_thi = mean_absolute_error(
            thi["gia"], np.polyval(he_so, x_thi))
        print(f"bậc {bac}: train {loi_hoc:.0f}, "
              f"test {loi_thi:.0f}")


# Bài 8.3: thêm từng đặc trưng vào mô hình giá nhà
def them_dac_trung():
    bang = pd.read_csv(DUONG_DAN)
    cac_cot = ["dien_tich", "phong_ngu",
               "cach_trung_tam", "tuoi_nha"]
    for so_cot in [1, 2, 3, 4]:
        dung = cac_cot[:so_cot]
        X_train, X_test, y_train, y_test = train_test_split(
            bang[dung], bang["gia"],
            test_size=0.2, random_state=42)
        mo_hinh = LinearRegression()
        mo_hinh.fit(X_train, y_train)
        loi_hoc = mean_absolute_error(
            y_train, mo_hinh.predict(X_train))
        loi_thi = mean_absolute_error(
            y_test, mo_hinh.predict(X_test))
        print(f"{so_cot} cột: train {loi_hoc:.0f}, "
              f"test {loi_thi:.0f}")


# Bài 8.2 (phần a): học trên cả bảng rồi đoán một căn mới
def hoc_ca_bang():
    bang = pd.read_csv(DUONG_DAN)
    X = bang[["dien_tich"]]     # 2 lớp ngoặc: X là bảng
    y = bang["gia"]             # 1 lớp ngoặc: y là 1 cột
    mo_hinh = LinearRegression()
    mo_hinh.fit(X, y)
    moi = pd.DataFrame({"dien_tich": [80]})
    doan = mo_hinh.predict(moi)
    a = mo_hinh.coef_[0]
    b = mo_hinh.intercept_
    print(f"a = {a:.1f}, b = {b:.1f}")
    print(f"Nhà 80 m2: đoán {doan[0]:.0f} triệu")


# Hình cho slide (chỉ cần chạy, không cần đọc để học bài)
def ve_hinh():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    hinh = Path(__file__).parent / "hinh"
    plt.rcParams.update({"font.size": 15})

    def luu(fig, ten):
        fig.tight_layout()
        fig.savefig(hinh / f"m8_{ten}.png", dpi=120)
        plt.close(fig)

    def khung(tieu_de, x="Diện tích (m2)", y="Giá (triệu đồng)"):
        fig, ax = plt.subplots(figsize=(10, 5.4))
        ax.set_title(tieu_de)
        ax.set_xlabel(x)
        ax.set_ylabel(y)
        return fig, ax

    xs = [35, 105]
    fig, ax = khung("Ba đường vẽ bằng mắt: đường nào sát nhất?")
    ax.scatter(DIEN_TICH, GIA, s=120, color="black", zorder=3)
    for a, b, ten in [(30, 500, "A"), (35, 400, "B"),
                      (40, 300, "C")]:
        ax.plot(xs, [doan_gia(a, b, x) for x in xs],
                label=f"Đường {ten}: {a} x diện tích + {b}")
    ax.legend()
    luu(fig, "ba_duong")

    fig, ax = khung("Sai số của đường B: đoạn đỏ ở từng căn nhà")
    ax.plot(xs, [doan_gia(35, 400, x) for x in xs])
    for x, y in zip(DIEN_TICH, GIA):
        doan = doan_gia(35, 400, x)
        ax.vlines(x, min(y, doan), max(y, doan), color="red", lw=4)
        ax.annotate(f"{abs(doan - y)}", (x, y),
                    xytext=(10, -14), textcoords="offset points")
    ax.scatter(DIEN_TICH, GIA, s=90, color="black", zorder=3)
    luu(fig, "sai_so")

    fig, ax = khung("Thử nhiều độ dốc a (giữ b = 400)",
                    "Độ dốc a", "MAE (triệu đồng)")
    cac_a = [25, 30, 35, 40, 45]
    maes = [mae_cua_duong(a, 400, DIEN_TICH, GIA) for a in cac_a]
    ax.plot(cac_a, maes, marker="o")
    for a, m in zip(cac_a, maes):
        ax.annotate(f"{m:.0f}", (a, m), xytext=(0, 10),
                    textcoords="offset points", ha="center")
    ax.set_ylim(0, 900)
    luu(fig, "mae_theo_a")

    bang = pd.read_csv(DUONG_DAN)
    X_train, X_test, y_train, y_test = train_test_split(
        bang[["dien_tich"]], bang["gia"],
        test_size=0.2, random_state=42)
    mo_hinh = LinearRegression().fit(X_train, y_train)
    hai_dau = pd.DataFrame({"dien_tich": [28, 146]})

    fig, ax = khung("320 nhà để học, 80 nhà cất làm đề thi "
                    "(dữ liệu mô phỏng)")
    ax.scatter(X_train, y_train, s=18, alpha=0.5,
               label="train (học)")
    ax.scatter(X_test, y_test, s=28, marker="x",
               label="test (thi)")
    ax.plot(hai_dau["dien_tich"], mo_hinh.predict(hai_dau),
            color="black", label="đường mô hình học được")
    ax.legend()
    luu(fig, "train_test")

    fig, ax = khung("Trên 80 nhà test: mô hình lệch ít hơn "
                    "cách đoán bừa", "", "MAE (triệu đồng)")
    tb = y_train.mean()
    hai = [mean_absolute_error(y_test, [tb] * len(y_test)),
           mean_absolute_error(y_test, mo_hinh.predict(X_test))]
    cot = ax.bar(["Luôn đoán trung bình", "Đường theo diện tích"],
                 hai, color=["gray", "tab:blue"])
    ax.bar_label(cot, fmt="%.0f")
    ax.set_ylim(0, 950)
    luu(fig, "baseline")

    du_lieu = lay_it_nha()
    hoc, thi = du_lieu["hoc"], du_lieu["thi"]
    luoi = np.linspace(hoc["dien_tich"].min(),
                       hoc["dien_tich"].max(), 500)
    fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharey=True)
    for ax, bac in zip(axes, [1, 3, 9]):
        he_so = np.polyfit(hoc["dien_tich"] / 100, hoc["gia"], bac)
        ax.scatter(thi["dien_tich"], thi["gia"], s=10, alpha=0.3,
                   color="gray", label="test")
        ax.scatter(hoc["dien_tich"], hoc["gia"], s=70,
                   color="black", label="train", zorder=3)
        ax.plot(luoi, np.polyval(he_so, luoi / 100), lw=2.5)
        ax.set_title(f"Bậc {bac}")
        ax.set_xlabel("Diện tích (m2)")
        ax.set_ylim(0, 7000)
    axes[0].set_ylabel("Giá (triệu đồng)")
    axes[0].legend()
    luu(fig, "ba_bac")

    fig, ax = khung("Thêm cột hữu ích: cả hai lỗi cùng giảm dần",
                    "Số cột đặc trưng", "MAE (triệu đồng)")
    so = ["1", "2", "3", "4"]
    ax.plot(so, [346, 346, 328, 314], marker="o", label="train")
    ax.plot(so, [415, 416, 378, 372], marker="o", label="test")
    ax.set_ylim(0, 500)
    ax.legend()
    luu(fig, "them_dac_trung")


if __name__ == "__main__":
    print(mae_cua_duong(30, 500, DIEN_TICH, GIA))
    print(mae_cua_duong(35, 400, DIEN_TICH, GIA))
    print(mae_cua_duong(40, 300, DIEN_TICH, GIA))
    print(tim_do_doc([25, 30, 35, 40, 45], 400, DIEN_TICH, GIA))
    hoc_ca_bang()
    hoc_gia_nha()
    print(thi_hoc_vet())
    so_sanh_bac()
    them_dac_trung()
    ve_hinh()
