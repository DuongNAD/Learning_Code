"""Vẽ mọi hình đề bài của Module 9 và chèn vào bai-9-1, 9-2, 9-3 và bai-tap-m9.

Chạy: python de_bai_m9.py. Kết quả trong hình được tính trên vài khách ví dụ, không viết hàm giải bài tập.
"""
import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score

from ve_de_bai import MAU, anh, bang, chen, chu as man_hinh, day, gia, tu_dien, ve
from ve_ml import (DAM, cap_nhat_so_tap, chu, cot, hang_khach, khoi, luu, mui, nguoi, o, tam, tong,
                   truc_so)


def so(v, n=3):
    return f"{round(float(v), n):g}".replace(".", ",")


# ---------------- Bản đồ ba loại đề (9.2b) ----------------
CHANG = [("Đề luyện", "507 khách", "mô hình HỌC"),
         ("Đề thi thử", "170 khách", "thử ngưỡng, rồi CHỌN"),
         ("Đề thi thật", "226 khách", "chấm MỘT lần")]


def ban_do(dang=(), doc=False, rong=None):
    """dang = các chặng đang dùng (1, 2, 3); các chặng khác mờ đi. doc = xếp dọc."""
    fig, ax = tam(*((rong or 380, 390) if doc else (rong or 620, 128)))
    for i, (t, n, v) in enumerate(CHANG):
        sang = not dang or i + 1 in dang
        mau = ["lam", "vang", "xanh"][i] if sang else "xam"
        if doc:
            x, y, w, h = 20, 8 + i * 134, fig.get_figwidth() * 100 - 40, 96
        else:
            w = (fig.get_figwidth() * 100 - 16 - 2 * 44) / 3
            x, y, h = 8 + i * (w + 44), 8, 112
        o(ax, x, y, w, h, "", mau, vien=DAM[mau] if sang else DAM["xam"], day=3 if dang and sang else 1.6)
        chu(ax, x + w / 2, y + h * 0.22, f"{i + 1}. {t}", 15, True)
        chu(ax, x + w / 2, y + h * 0.52, n, 12)
        chu(ax, x + w / 2, y + h * 0.80, v, 11 if not doc else 12, True)
        if i < 2:
            if doc:
                mui(ax, x + w / 2, y + h + 4, x + w / 2, y + 130)
            else:
                mui(ax, x + w + 6, y + h / 2, x + w + 40, y + h / 2)
    return fig


def chang(n, rong=420):
    """Vạch nhỏ: đang dùng chặng nào trong ba loại đề."""
    fig, ax = tam(rong, 52)
    w = (rong - 8 - 2 * 24) / 3
    for i, (t, _, _) in enumerate(CHANG):
        x = 4 + i * (w + 24)
        dang = i + 1 == n
        o(ax, x, 6, w, 40, t, "vang" if dang else "xam", 13 if dang else 12, dang,
          DAM["vang"] if dang else DAM["xam"], 3 if dang else 1)
        if i < 2:
            mui(ax, x + w + 3, 26, x + w + 22, 26)
    return khoi(fig, "đang dùng")


luu(ban_do(), "m9-ban-do")
luu(ban_do(doc=True), "m9-ban-do-doc")
luu(ban_do((2, 3), doc=True), "m9-ban-do-doc-2-3")

# ---------------- "Thử ngay" và Bước 3 ----------------

# 9.1a: accuracy
that, doan = [1, 0, 1, 0, 0], [0, 0, 1, 0, 0]
dung = [i for i in range(5) if that[i] == doan[i]]
ve("tn-9-1a", [hang_khach(that, doan, khoanh=dung)], "tỉ lệ đoán đúng trên tất cả khách (cột vàng là đúng)",
   [gia(float(accuracy_score(that, doan)), "accuracy", to="xanh")], ("Ví dụ 5 khách khác", "Cần ra"))

# 9.1b: bỏ sót
that, doan = [1, 0, 1, 1, 0, 1], [0, 0, 1, 0, 1, 0]
sot = [i for i in range(6) if that[i] == 1 and doan[i] == 0]
ve("tn-9-1b", [hang_khach(that, doan, khoanh=sot, buoc=50)], "đếm khách đi thật mà không được báo (cột vàng)",
   [gia(int(confusion_matrix(that, doan)[1, 0]), "bo_sot", to="xanh")], ("Ví dụ 6 khách khác", "Cần ra"))

# 9.1c: precision, recall rồi F1
that, doan = [1, 1, 1, 0, 0, 1], [1, 1, 1, 1, 1, 0]
p, r = float(precision_score(that, doan)), float(recall_score(that, doan))
ve("tn-9-1c", [hang_khach(that, doan, buoc=50),
               man_hinh(f"precision = {so(p)}   (báo 5, đúng 3)\nrecall    = {so(r)}  (đi thật 4, tìm được 3)")],
   "gộp hai điểm thành một số, điểm thấp kéo nó xuống", [gia(round(float(f1_score(that, doan)), 3), "f1", to="xanh")],
   ("Ví dụ 6 khách khác", "Cần ra"), doc=False)


# 9.2a: điểm -> xác suất
def duong_s(z0, rong=380, cao=240):
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(rong / 100, cao / 100), dpi=200)
    ax = fig.add_axes([0.13, 0.17, 0.83, 0.77])
    z = np.linspace(-6, 6, 200)
    ax.plot(z, 1 / (1 + np.exp(-z)), lw=3, color=DAM["lam"])
    p0 = 1 / (1 + np.exp(-z0))
    ax.plot([z0, z0, -6], [0, p0, p0], color="#ea580c", lw=1.8, ls=(0, (4, 2)))
    ax.scatter([z0], [p0], s=110, color="#ea580c", zorder=3)
    ax.set_xlabel("điểm z", fontsize=12, labelpad=1)
    ax.set_ylabel("xác suất", fontsize=12, labelpad=1)
    ax.set_ylim(0, 1.04)
    ax.set_yticks([0, 0.5, 1], ["0", "0,5", "1"])
    ax.tick_params(labelsize=11)
    ax.set_xticks([-6, -3, 0, 3, 6])
    return khoi(fig)


z0 = -1.0
ve("tn-9-2a", [gia(int(z0), "điểm z"), duong_s(z0)], "đưa điểm qua đường chữ S, đọc xác suất",
   [gia(round(float(1 / (1 + np.exp(-z0))), 3), "xác suất", to="xanh")], ("Ví dụ: điểm khác", "Cần ra"), doc=False)

# 9.2b: chọn ngưỡng rẻ nhất
nguong, nham, sot = np.array([0.3, 0.5, 0.7]), np.array([12, 5, 1]), np.array([2, 4, 9])
phi = nham * 1 + sot * 3
re_nhat = int(np.argmin(phi))
ve("tn-9-2b", [chang(2),
               bang(["ngưỡng", "báo nhầm", "bỏ sót"], [[float(a), int(b), int(c)] for a, b, c in zip(nguong, nham, sot)])],
   "nhầm tốn 1, sót tốn 3: tính giá từng mức, lấy mức rẻ nhất",
   [bang(["ngưỡng", "chi phí"], [[float(a), int(c)] for a, c in zip(nguong, phi)], to_hang={re_nhat: "xanh"}),
    gia(float(nguong[re_nhat]), "nguong_chon", to="xanh")], ("Ví dụ số khác", "Cần ra"), doc=False)

# 9.2b: recall trên đề thi thật
xs, that = [0.08, 0.2, 0.33, 0.55, 0.72, 0.9], np.array([0, 1, 0, 0, 1, 1])
ng = 0.3
bao = (np.array(xs) >= ng).astype(int)
ve("tn-9-2b-2", [chang(3), truc_so(xs, list(that), [ng], rong=450)],
   "trong những người đi thật, ngưỡng này tìm được bao nhiêu phần?",
   [gia(round(float(recall_score(that, bao)), 3), "recall_that", to="xanh")], ("Ví dụ 6 khách khác", "Cần ra"), doc=False)

# 9.3a: cây không giới hạn, chấm trên test
that, doan = [0, 1, 0, 0, 1, 0, 1, 0], [0, 0, 1, 0, 1, 0, 0, 0]
khop = [i for i in range(8) if that[i] == doan[i]]
ve("tn-9-3a", [man_hinh("cây hỏi bao nhiêu câu cũng được"), hang_khach(that, doan, khoanh=khop, buoc=48,
                                                                     ten_hang=("thật", "cây"))],
   "cho cây không giới hạn học, rồi đếm tỉ lệ đúng trên đề thi thật",
   [gia(float(accuracy_score(that, doan)), "dung_test", to="xanh")], ("Ví dụ 8 khách test", "Cần ra"), doc=False)

# 9.3b: trung bình, rồi đếm lượt thấp
d = [0.6, 0.4, 0.5]
ve("tn-9-3b", [cot(d, ["lượt 1", "lượt 2", "lượt 3"])], "tìm mức trung bình của các lượt",
   [gia(round(float(np.mean(d)), 3), "trung_binh", to="xanh")], ("Ví dụ 3 điểm khác", "Cần ra"))
d = [0.8, 0.6, 0.9, 0.5, 0.7]
tb = float(np.mean(d))
thap = [i for i, v in enumerate(d) if v < tb - 1e-9]
ve("tn-9-3b-2", [cot(d, [f"lượt {i}" for i in range(1, 6)], duong=tb, vang=thap, nhan_duong=f"trung bình {so(tb)}",
                     rong=420)],
   "đếm số lượt thấp hơn mức trung bình (cột vàng)", [gia(len(thap), "so_luot_thap", to="xanh")],
   ("Ví dụ 5 điểm khác", "Cần ra"))

# ---------------- Năm bài tập của Module 9 ----------------
that, doan = np.array([0, 1, 1, 0, 1]), np.array([1, 1, 0, 0, 0])
ve("bt-9-1", [hang_khach(list(that), list(doan), khoanh=list(np.where(that != doan)[0]))],
   "ghi vị trí đoán sai, tách riêng bỏ sót và báo nhầm",
   [tu_dien({"bo_sot": np.where((that == 1) & (doan == 0))[0].tolist(),
             "bao_nham": np.where((that == 0) & (doan == 1))[0].tolist()}, to="xanh")], ("Có gì: 5 khách", "Cần ra: dict"))

hang = [[2, 3, 2], [0, 0, 2]]
ra = []
for dg, nh, so_sot in hang:
    t = [1] * dg + [0] * nh + [1] * so_sot
    dd = [1] * dg + [1] * nh + [0] * so_sot
    diem = [float(f(t, dd, zero_division=0)) for f in (precision_score, recall_score, f1_score)]
    ra.append([round(v, 3) if v else 0 for v in diem])
ve("bt-9-2", [bang(["báo đúng", "báo nhầm", "bỏ sót"], hang, to_hang={1: "vang"})],
   "ra ba điểm; không chia được thì điểm đó là 0",
   [bang(["precision", "recall", "f1"], ra, to_cot={0: "xanh", 1: "xanh", 2: "xanh"})], ("Hai ví dụ", "Cần ra"), doc=False)

xs = [0.15, 0.35, 0.6, 0.85]
cac = [0.35, 0.7]
ve("bt-9-3", [truc_so(xs, None, cac, rong=440), day(cac, "cac_nguong", to="vang")],
   "mỗi ngưỡng: đếm khách từ vạch đó sang phải (đứng ngay vạch cũng tính)",
   [tu_dien({n: int((np.array(xs) >= n).sum()) for n in cac}, to="xanh")], ("4 xác suất, 2 ngưỡng", "Cần ra: dict"), doc=False)

nguong, nham, sot = np.array([0.25, 0.5, 0.75]), np.array([10, 4, 0]), np.array([1, 3, 8])
phi = nham * 1 + sot * 4
k = int(np.argmin(phi))
ve("bt-9-4", [bang(["nguong", "bao_nham", "bo_sot"], [[float(a), int(b), int(c)] for a, b, c in zip(nguong, nham, sot)], "bang"),
              man_hinh("báo nhầm giá 1, bỏ sót giá 4")],
   "lấy ngưỡng tốn ít nhất; bằng giá thì lấy dòng đứng trên",
   [bang(["nguong", "chi phí"], [[float(a), int(c)] for a, c in zip(nguong, phi)], to_hang={k: "xanh"}),
    gia(float(nguong[k]), "trả về", to="xanh")], ("Có gì", "Cần ra: một ngưỡng"))

d = [0.4, 0.8, 0.6]
tb, kh = float(np.mean(d)), float(np.ptp(d))
ve("bt-9-5", [cot(d, ["lượt 1", "lượt 2", "lượt 3"], duong=tb, nhan_duong="mức trung bình")],
   "tóm thành mức trung bình và khoảng cách từ thấp nhất tới cao nhất",
   [tu_dien({"trung_binh": round(tb, 2), "khoang": round(kh, 2)}, to="xanh")], ("Điểm của 3 lượt", "Cần ra: dict"))


# Bản đồ 5 bài
def v_khach(ax, x, y):
    for i, m in enumerate(["lam", "hong", "lam", "hong"]):
        nguoi(ax, x + 60 + i * 56, y + 36, m, "")
    o(ax, x + 210, y + 6, 36, 64, "", "none", vien=DAM["vang"], day=3)
    chu(ax, x + 156, y + 104, "sai ở vị trí nào?", 12)


def v_ba_o(ax, x, y):
    for i, (t, m) in enumerate([("đúng", "xanh"), ("nhầm", "vang"), ("sót", "hong")]):
        o(ax, x + 12 + i * 102, y + 4, 92, 36, t, m, 12)
    mui(ax, x + 156, y + 46, x + 156, y + 68)
    for i, t in enumerate(["precision", "recall", "F1"]):
        o(ax, x + 12 + i * 102, y + 74, 92, 36, t, "lam", 12)


def v_truc(ax, x, y):
    ax.plot([x + 16, x + 296], [y + 62, y + 62], color="#64748b", lw=2)
    for p in (0.1, 0.35, 0.6, 0.85):
        ax.scatter([x + 16 + 280 * p], [y + 62], s=90, color=DAM["lam"], zorder=3)
    ax.plot([x + 156, x + 156], [y + 30, y + 90], color="#ea580c", lw=2.4, ls="--")
    chu(ax, x + 156, y + 16, "ngưỡng", 12, True, "#c2410c")
    chu(ax, x + 232, y + 100, "mấy người bị báo?", 11)


def v_gia(ax, x, y):
    for i, (n, g, m) in enumerate([("0,3", "21", "trang"), ("0,5", "17", "xanh"), ("0,7", "30", "trang")]):
        o(ax, x + 30, y + 4 + i * 38, 100, 34, n, m, 12)
        o(ax, x + 140, y + 4 + i * 38, 140, 34, "giá " + g, m, 12)


def v_cot(ax, x, y):
    for i, h in enumerate([50, 90, 70]):
        o(ax, x + 70 + i * 62, y + 110 - h, 46, h, "", "lam")
    ax.plot([x + 56, x + 256], [y + 40, y + 40], color="#ea580c", lw=2.2, ls="--")


tong("bt-9-tong", [("Vị trí đoán sai", "bỏ sót ở đâu, báo nhầm ở đâu"), ("Ba điểm số", "từ ba ô đã đếm"),
                   ("Đếm người bị báo", "với từng ngưỡng"), ("Ngưỡng rẻ nhất", "theo giá mỗi kiểu sai"),
                   ("Tóm tắt 5 lượt", "trung bình và khoảng")], [v_khach, v_ba_o, v_truc, v_gia, v_cot])

# ---------------- Chèn vào notebook ----------------
chen("bai-9-1", "accuracy = None", "tn-9-1a", "Hai hàng khách thật và đoán của một ví dụ khác, cần ra tỉ lệ đoán đúng",
     "Tính **tỉ lệ đoán đúng** của `doan` so với `that` ở Bước 2.")
chen("bai-9-1", "bo_sot = None", "tn-9-1b", "Cột vàng là khách đi thật mà không được báo, cần ra số khách như vậy",
     "Đếm số khách **bỏ sót**.")
chen("bai-9-1", "f1 = None", "tn-9-1c", "Từ precision và recall ra một số F1",
     "Gộp `precision` và `recall` ở Bước 2 thành **một số F1**.")
chen("bai-9-2", "p0 = None", "tn-9-2a", "Đường chữ S với điểm âm một, cần ra xác suất",
     "Làm như hình, nhưng với **điểm z = 0**.")
chen("bai-9-2", "print(\"đề thi thật (cất đi):\"", "m9-ban-do",
     "Ba chặng: đề luyện để học, đề thi thử để chọn, đề thi thật chấm một lần", "Bản đồ ba loại đề của cả Phần b:")
chen("bai-9-2", "nguong_chon = None", "tn-9-2b", "Bảng ngưỡng ví dụ, tính giá từng mức và chọn mức rẻ nhất",
     "**Đang dùng: đề thi thử.** Tìm ngưỡng rẻ nhất (nhầm tốn 1, sót tốn 5).")
chen("bai-9-2", "recall_that = None", "tn-9-2b-2", "Trục xác suất với ngưỡng, cần ra recall trên đề thi thật",
     "**Đang dùng: đề thi thật.** Tính recall với ngưỡng bạn vừa chọn.")
chen("bai-9-3", "dung_test = None", "tn-9-3a", "Đoán của cây không giới hạn so với sự thật, cần ra tỉ lệ đúng",
     "Học một cây **không giới hạn** rồi tính tỉ lệ đúng trên test.")
chen("bai-9-3", "trung_binh = None", "tn-9-3b", "Ba cột điểm, cần ra trung bình", "Tính **trung bình** năm điểm recall.")
chen("bai-9-3", "so_luot_thap = None", "tn-9-3b-2", "Năm cột điểm, cột vàng thấp hơn trung bình, cần ra số cột vàng",
     "Đếm số lượt **thấp hơn trung bình**.")
cap_nhat_so_tap("bai-tap-m9")
print("xong Module 9")
