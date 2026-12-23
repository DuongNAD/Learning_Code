"""Vẽ mọi hình đề bài của Module 8 (đường thẳng, scikit-learn) và chèn vào bai-8-1 … 8-3, bai-tap-m8.

Chạy: python de_bai_m8.py
Mọi con số trong hình được tính thật trên vài điểm tự đặt, khác dữ liệu của ô chấm.
"""
import base64
import json
import tempfile
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

from ve_de_bai import DAY, NB, anh, bang, chen, chu, day, gia, tu_dien, ve

TAM = Path(tempfile.mkdtemp())
LAM, HONG, XANH, DO, XAM, MUC, VANG = "#2563eb", "#db2777", "#16a34a", "#dc2626", "#94a3b8", "#0f172a", "#f59e0b"
plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans"})


# ---------------- Công cụ vẽ ----------------

def so(v):
    return round(float(v), 2)


def gon(v):
    v = so(v)
    return int(v) if v == int(v) else v


def luu_tam(fig, ten, rong):
    p = TAM / f"{ten}.png"
    fig.savefig(p)
    plt.close(fig)
    return anh(p, rong=rong)


def ve_truc(ax, x, y, duong=(), que=None, thi=None, xl="", yl="", diem_moi=None):
    """Chấm là số thật, đường là số đoán, que đỏ dọc là sai số. duong = [(a, b, màu, tên)]."""
    ax.scatter(x, y, s=75, color=MUC, zorder=4)
    tat_x = list(x) + (list(thi[0]) if thi else []) + ([diem_moi] if diem_moi is not None else [])
    xs = np.array([min(tat_x), max(tat_x)])
    for a, b, mau, nhan in duong:
        ax.plot(xs, a * xs + b, color=mau, linewidth=2.5, label=nhan)
    if thi:
        ax.scatter(*thi, marker="X", s=130, color=HONG, zorder=5)
    if que:
        a, b = que
        for u, v in zip(*((thi if thi else (x, y)))):
            ax.plot([u, u], [v, a * u + b], color=DO, linewidth=3, zorder=3)
    if diem_moi is not None:
        a, b = duong[0][0], duong[0][1]
        ax.plot([diem_moi, diem_moi], [ax.get_ylim()[0], a * diem_moi + b], color=VANG, linestyle="--", linewidth=2)
        ax.scatter(diem_moi, a * diem_moi + b, s=170, color=VANG, edgecolor=MUC, zorder=6)
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    for c in ("right", "top"):
        ax.spines[c].set_visible(False)
    if any(d[3] for d in duong):
        ax.legend(fontsize=11, frameon=False)


def do_thi(ten, x, y, rong=380, cao=250, **k):
    fig, ax = plt.subplots(figsize=(rong / 100, cao / 100), dpi=200)
    ve_truc(ax, x, y, **k)
    fig.tight_layout(pad=0.4)
    return luu_tam(fig, ten, rong)


def hai_do_thi(ten, trai, phai, rong=430, cao=220):
    fig, axs = plt.subplots(1, 2, figsize=(rong / 100, cao / 100), dpi=200, sharey=True)
    for ax, (tieu_de, k) in zip(axs, (trai, phai)):
        ve_truc(ax, **k)
        ax.set_title(tieu_de, fontsize=13, fontweight="bold")
        ax.set_xticks([])
    fig.tight_layout(pad=0.4)
    return luu_tam(fig, ten, rong)


def cot_loi(ten, nhan, gt, mau, rong=330, cao=200):
    fig, ax = plt.subplots(figsize=(rong / 100, cao / 100), dpi=200)
    ax.bar(nhan, gt, color=mau)
    for i, v in enumerate(gt):
        ax.text(i, v, f"{gon(v)}", ha="center", va="bottom", fontsize=14, fontweight="bold")
    ax.set_ylim(0, max(gt) * 1.22)
    ax.set_yticks([])
    for c in ("left", "right", "top"):
        ax.spines[c].set_visible(False)
    fig.tight_layout(pad=0.3)
    return luu_tam(fig, ten, rong)


def mae(a, b, x, y):
    return float(np.mean([abs(a * u + b - v) for u, v in zip(x, y)]))


def hoc(x, y):
    m = LinearRegression().fit(np.array(x, float).reshape(-1, 1), y)
    return float(m.coef_[0]), float(m.intercept_)


# ---------------- Bước 3 của notebook và "Thử ngay" ----------------

# 8.1a: đoán cho cả list
nhiet = [20, 25, 30]
doan = [3 * t - 10 for t in nhiet]
ve("tn-8-1a", [day(nhiet, "nhiet_do"), chu("số ly = 3 * nhiệt độ - 10")], "đoán số ly cho từng ngày, giữ đúng thứ tự",
   [do_thi("t1", nhiet, doan, duong=[(3, -10, LAM, "")], xl="nhiệt độ", yl="số ly đoán", cao=220),
    day(doan, "ly_doan", to="xanh")], ("Ví dụ công thức khác", "Cần ra"))

# 8.1b: MAE của một đường
x, y = [10, 30, 40], [9, 15, 26]
hinh = do_thi("t2", x, y, duong=[(0.6, 0, LAM, "đường B")], que=(0.6, 0), xl="số trang", yl="giá", cao=240)
ve("tn-8-1b", [bang(["so_trang", "gia_in"], [list(h) for h in zip(x, y)])], "đo mỗi que đỏ dài bao nhiêu rồi lấy trung bình",
   [hinh, gia(gon(mae(0.6, 0, x, y)), "mae_B", to="xanh")], ("Ví dụ: đường giá = 0.6 * trang", "Cần ra"))

# 8.1b: chọn độ dốc
x, y = [10, 20, 30], [6, 9, 13]
cac_a = [0.2, 0.35, 0.5]
loi = {a: so(mae(a, 2, x, y)) for a in cac_a}
tot = min(loi, key=loi.get)
ve("tn-8-1b-2", [do_thi("t3", x, y, duong=[(a, 2, m, f"a = {a}") for a, m in zip(cac_a, (XAM, XANH, HONG))], cao=240),
                 chu("b = 2 giữ nguyên, thử từng a")], "tính MAE cho từng đường, giữ đường sai ít nhất",
   [bang(["a", "MAE"], [[a, loi[a]] for a in cac_a], to_hang={cac_a.index(tot): "xanh"}), gia(tot, "a_tot", to="xanh")],
   ("Ví dụ 3 đường", "Cần ra"))

# 8.2a: học từ cột khác rồi đoán một căn
x, y = [1, 2, 4, 6], [52, 49, 40, 33]
a, b = hoc(x, y)
ve("tn-8-2a", [bang(["tuoi_xe", "gia"], [list(h) for h in zip(x, y)], "xe cũ (ví dụ)")], "cho máy học đường thẳng, rồi đoán xe 3 tuổi",
   [do_thi("t4", x, y, duong=[(a, b, LAM, "")], diem_moi=3, xl="tuổi xe", yl="giá", cao=230),
    tu_dien({"a (hệ số)": gon(a), "giá xe 3 tuổi": gon(a * 3 + b)}, to="xanh")], ("Ví dụ khác", "Cần ra"))

# 8.2a: dấu của a
duong_len = dict(x=[1, 2, 3, 4], y=[2, 4, 5, 7], duong=[(1.6, 0.5, LAM, "")])
duong_xuong = dict(x=[1, 2, 3, 4], y=[7, 6, 3, 2], duong=[(-1.8, 9, LAM, "")])
ve("tn-8-2a-2", [hai_do_thi("t5", ("đi lên", duong_len), ("đi xuống", duong_xuong))],
   "in a ra, xem nó âm hay dương", [chu('đi lên:   a dương  ->  "duong"\nđi xuống: a âm     ->  "am"', "dau_cua_a")],
   ("Hai trường hợp", "Cần ra: chọn một"), doc=False)

# 8.2b: baseline và mô hình trên đề thi
x, y = [1, 2, 4, 5], [12, 19, 41, 49]
thi = ([3, 6], [33, 57])
a, b = hoc(x, y)
tb = float(np.mean(y))
mae_nen, mae_mo = mae(0, tb, *thi), mae(a, b, *thi)
ve("tn-8-2b", [hai_do_thi("t6", ("luôn đoán trung bình", dict(x=x, y=y, duong=[(0, tb, XAM, "")], que=(0, tb), thi=thi)),
                          ("đường máy học", dict(x=x, y=y, duong=[(a, b, LAM, "")], que=(a, b), thi=thi)), rong=460),
               chu("chấm đen: học. dấu X: thi")], "đo độ lệch trung bình của hai cách đoán, chỉ trên đề thi",
   [tu_dien({"mae_baseline": gon(mae_nen), "mae_phong": gon(mae_mo)}, to="xanh")], ("Ví dụ khác", "Cần ra"), doc=False)

# 8.2b: có giúp không (ví dụ là trường hợp không giúp)
ve("tn-8-2b-2", [cot_loi("t7", ["đoán\ntrung bình", "mô hình"], [500, 520], [XAM, LAM])],
   "mô hình có sai ít hơn cách đoán trung bình không?", [gia(520 < 500, "co_giup", to="xanh")],
   ("Ví dụ: MAE trên đề thi", "Cần ra"))

# 8.3a: đường cong bậc cao trên vài điểm
rng = np.random.default_rng(5)
xh = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
yh = np.array([3.0, 6.0, 5.0, 9.0, 10.0])
xt = np.array([1.5, 2.6, 3.5, 4.6])
yt = np.array([4.0, 5.0, 7.0, 9.0])
he = np.polyfit(xh, yh, 4)
loi_h = np.mean(np.abs(np.polyval(he, xh) - yh))
loi_t = np.mean(np.abs(np.polyval(he, xt) - yt))
fig, ax = plt.subplots(figsize=(4.2, 2.7), dpi=200)
xx = np.linspace(1, 5, 200)
ax.plot(xx, np.polyval(he, xx), color=LAM, linewidth=2.5)
ax.scatter(xh, yh, s=75, color=MUC, zorder=4)
ax.scatter(xt, yt, marker="X", s=120, color=HONG, zorder=4)
for u, v in zip(xt, yt):
    ax.plot([u, u], [v, np.polyval(he, u)], color=DO, linewidth=3)
ax.set_xticks([])
ax.set_yticks([])
ax.set_title("đen: học, X hồng: thi", fontsize=13)
fig.tight_layout(pad=0.4)
ve("tn-8-3a", [luu_tam(fig, "t8", 420)], "đo lỗi riêng trên chấm đã học và trên đề thi",
   [tu_dien({"lỗi train": gon(loi_h), "lỗi test": gon(loi_t)}, to="xanh")], ("Ví dụ: đường cong bậc 4", "Cần ra: hai số"))

# 8.3a: đọc bệnh
ve("tn-8-3a-2", [cot_loi("t9", ["train", "test"], [2, 900], [LAM, HONG])], "nhìn hai cột lỗi, gọi tên bệnh",
   [chu('"hoc vet"      train đẹp, test tệ\n"hoc qua it"   cả hai đều tệ', "benh: chọn một")],
   ("Ví dụ: hai số lỗi", "Cần ra"))

# 8.3b: thêm cột
xs = np.array([[50, 8, 20], [60, 2, 5], [70, 10, 30], [80, 4, 2], [90, 9, 12], [100, 3, 25], [55, 3, 1], [85, 7, 15]], float)
ys = xs @ [30, -60, -8] + 1200 + np.array([40, -30, 20, -25, 35, -15, 10, -20])
ket = []
for k in (1, 2, 3):
    m = LinearRegression().fit(xs[:6, :k], ys[:6])
    ket.append(float(np.mean(np.abs(m.predict(xs[6:, :k]) - ys[6:]))))
ve("tn-8-3b", [bang(["diện tích", "km", "tuổi"], [[int(v) for v in h] for h in xs[:4]], "nhà (ví dụ)", to_cot={2: "vang"})],
   "cho máy học thêm cột tuổi, đo lại lỗi",
   [cot_loi("t10", ["1 cột", "2 cột", "3 cột"], [round(v) for v in ket], [XAM, XAM, XANH]), chu("lỗi test của 3 cột -> ba_cot")],
   ("Ví dụ khác", "Cần ra"))

# 8.3b: hàm chẩn đoán
ng = 100
ca = [(300, 320, "hoc qua it"), (5, 400, "hoc vet"), (40, 50, "on")]
ve("tn-8-3b-2", [bang(["loi_train", "loi_test"], [[p, q] for p, q, _ in ca], f"nguong = {ng}",
                      to_o={(0, 0): "vang", (1, 1): "vang"})], "hỏi lỗi train trước, rồi mới hỏi lỗi test",
   [bang(["trả về"], [['"' + t + '"'] for _, _, t in ca], " ", to_cot={0: "xanh"})], ("Có gì (lỗi to tô vàng)", "Cần ra"))


# ---------------- Bài tập 1-5 của Module ----------------

# Bài 1
that, dn = [50, 70, 90], [45, 80, 90]
ss = [abs(p - q) for p, q in zip(that, dn)]
ve("bt-8-1", [bang(["gia_that", "gia_doan"], [list(h) for h in zip(that, dn)])], "mỗi căn lệch bao xa, và lệch trung bình",
   [tu_dien({"sai_so": str(ss), "mae": so(sum(ss) / len(ss))}, "dict trả về", to="xanh")])

# Bài 2
x, y = [1, 2, 3], [25, 45, 65]
ds_d = [{"a": 15, "b": 10}, {"a": 20, "b": 5}, {"a": 25, "b": 0}]
loi = [mae(d["a"], d["b"], x, y) for d in ds_d]
i = int(np.argmin(loi))
ve("bt-8-2", [do_thi("b2", x, y, duong=[(d["a"], d["b"], m, f"a={d['a']}, b={d['b']}") for d, m in zip(ds_d, (XAM, XANH, HONG))], cao=250)],
   "trong các đường, chọn đường đoán sai ít nhất", [tu_dien({**ds_d[i], "mae": loi[i]}, "dict trả về", to="xanh")])

# Bài 3
x, y = [40, 60, 80], [1500, 2100, 2700]
a, b = hoc(x, y)
ve("bt-8-3", [bang(["m2", "gia"], [list(h) for h in zip(x, y)], "bang")], "máy học từ cả bảng, rồi đoán căn 100 m2",
   [do_thi("b3", x, y, duong=[(a, b, LAM, "")], diem_moi=100, xl="m2", yl="giá", cao=230), gia(round(a * 100 + b), "giá đoán", to="xanh")])

# Bài 4 và 5
x, y = [30, 50, 60, 80, 90, 110], [1400, 2100, 2200, 3300, 3200, 4300]
thi = ([40, 100], [1900, 3600])
a, b = hoc(x, y)
tr, te = mae(a, b, x, y), mae(a, b, *thi)
h4 = do_thi("b4", x, y, duong=[(a, b, LAM, "")], thi=thi, que=(a, b), xl="m2", yl="giá", cao=250)
r4 = tu_dien({"train": round(tr), "test": round(te)}, "dict trả về", to="xanh")
ve("bt-8-4", [h4, chu("chấm đen: học. dấu X: thi\nque đỏ: sai số trên đề thi")], "học từ chấm đen, rồi đo lỗi ở cả hai phần", [r4])
tb = float(np.mean(y))
nen = mae(0, tb, *thi)
h5 = hai_do_thi("b5", ("baseline", dict(x=x, y=y, duong=[(0, tb, XAM, "")], que=(0, tb), thi=thi)),
                ("mô hình", dict(x=x, y=y, duong=[(a, b, LAM, "")], que=(a, b), thi=thi)), rong=450, cao=240)
r5 = tu_dien({"baseline": round(nen), "mo_hinh": round(te), "tot_hon": bool(te < nen)}, "dict trả về", to="xanh")
ve("bt-8-5", [h5, chu("baseline: đoán trung bình phần học")], "so lỗi trên đề thi của hai cách đoán", [r5], doc=False)

# Hình tổng cho slide "5 bài tập"
fig, axs = plt.subplots(2, 3, figsize=(10.4, 5.3), dpi=200)
for ax in axs.flat:
    ax.set_xticks([])
    ax.set_yticks([])
px, py = np.array([1, 2, 3, 4]), np.array([2.0, 3.2, 3.6, 5.2])


def o(ax, tieu_de, ra):
    ax.set_title(tieu_de, fontsize=14, fontweight="bold")
    ax.set_xlabel("ra: " + ra, fontsize=13, color="#15803d")


ax = axs[0, 0]
ax.scatter(px, py, color=MUC, s=50)
ax.plot(px, px + 1, color=LAM, linewidth=2.5)
for u, v in zip(px, py):
    ax.plot([u, u], [v, u + 1], color=DO, linewidth=3)
o(ax, "1. Đo sai số", "từng sai số, MAE")
ax = axs[0, 1]
ax.scatter(px, py, color=MUC, s=50)
for a_, m in ((0.5, XAM), (1, XANH), (1.6, XAM)):
    ax.plot(px, a_ * (px - 1) + 2.2, color=m, linewidth=2.5)
o(ax, "2. Chọn đường", "đường sai ít nhất")
ax = axs[0, 2]
ax.scatter(px, py, color=MUC, s=50)
ax.plot([1, 5], [2, 5.9], color=LAM, linewidth=2.5)
ax.scatter(5, 5.9, s=150, color=VANG, edgecolor=MUC, zorder=4)
o(ax, "3. Đoán một căn mới", "một giá")
ax = axs[1, 0]
ax.scatter(px, py, color=MUC, s=50)
ax.scatter([1.5, 3.5], [3.1, 4.1], marker="X", s=90, color=HONG)
ax.plot(px, px + 1, color=LAM, linewidth=2.5)
o(ax, "4. Học phần này, thi phần kia", "lỗi train, lỗi test")
ax = axs[1, 1]
ax.bar(["đoán\ntrung bình", "mô hình"], [7, 4], color=[XAM, LAM])
ax.set_xticks([0, 1], ["đoán trung bình", "mô hình"], fontsize=12)
o(ax, "5. Có hơn đoán bừa?", "hai lỗi, hơn hay không")
ax = axs[1, 2]
ax.axis("off")
ax.text(0.5, 0.55, "Làm trong sổ\nbai-tap-m8.ipynb\nmỗi lần một bài", ha="center", va="center", fontsize=15, fontweight="bold", color=LAM)
fig.tight_layout(pad=0.8)
fig.savefig(DAY / "bt-8-tong.png", dpi=110)
plt.close(fig)


# ---------------- Chèn vào notebook ----------------

chen("bai-8-1", "ly_doan", "tn-8-1a", "Ba nhiệt độ và một công thức, cần ra list số ly đoán", "Đoán **số ly** cho từng nhiệt độ.")
chen("bai-8-1", "mae_B", "tn-8-1b", "Chấm là giá thật, que đỏ là sai số, cần ra MAE", "Tính **MAE** của đường B.")
chen("bai-8-1", "a_tot", "tn-8-1b-2", "Ba đường qua các chấm, cần ra độ dốc có MAE nhỏ nhất", "Tìm **độ dốc** đoán sai ít nhất.")
chen("bai-8-2", "mo_xa", "tn-8-2a", "Bảng nhỏ, đường thẳng máy học và một điểm đoán mới", "Cho máy **học theo cột khác** rồi đoán một căn.")
chen("bai-8-2", "dau_cua_a", "tn-8-2a-2", "Một đường đi lên và một đường đi xuống", "Cho biết `a_xa` **âm hay dương**.")
chen("bai-8-2", "mae_baseline", "tn-8-2b", "Hai cách đoán trên cùng đề thi, cần ra hai lỗi trung bình", "Đo **lỗi của baseline và của mô hình**.")
chen("bai-8-2", "co_giup", "tn-8-2b-2", "Hai cột lỗi, cần ra True hoặc False", "Trả lời: mô hình **có giúp** không?")
chen("bai-8-3", "train_9", "tn-8-3a", "Đường cong đi qua hết chấm đã học nhưng xa đề thi", "Đo **hai lỗi** của đường bậc 9.")
chen("bai-8-3", "biến benh", "tn-8-3a-2", "Cột lỗi train thấp, cột lỗi test cao, cần gọi tên bệnh", "Gọi tên **bệnh** của đường bậc 9.")
chen("bai-8-3", "ba_cot", "tn-8-3b", "Bảng nhà ba cột và lỗi giảm khi thêm cột", "Cho máy học với **ba cột**.")
chen("bai-8-3", "chan_doan(loi_train", "tn-8-3b-2", "Ba cặp lỗi train và test, cần ra ba chẩn đoán", "Viết hàm **chẩn đoán** từ hai con số lỗi.")


def cap_nhat_bai_tap(so_module):
    """Thay hình trong sổ bài tập: các ô chữ có metadata hinh."""
    p = NB / f"bai-tap-m{so_module}.ipynb"
    if not p.exists():
        return
    nb = json.loads(p.read_text(encoding="utf-8"))
    for c in nb["cells"]:
        ten = c.get("metadata", {}).get("hinh")
        if ten:
            b64 = base64.b64encode((DAY / f"{ten}.png").read_bytes()).decode()
            c["source"] = [f"![{c['metadata']['mo_ta']}](data:image/png;base64,{b64})"]
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


cap_nhat_bai_tap(8)
print("xong Module 8")
