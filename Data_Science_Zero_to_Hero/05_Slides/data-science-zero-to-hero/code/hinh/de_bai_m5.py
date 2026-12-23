"""Vẽ mọi hình đề bài của Module 5 (thống kê) và chèn vào bai-5-1 … 5-4, bai-tap-m5.

Chạy: python de_bai_m5.py
Con số trong hình được tính thật trên dữ liệu tí hon tự đặt, khác dữ liệu của ô chấm.
"""
import base64
import io
import json
import math
import statistics
import sys
import tempfile
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Circle, Ellipse

from ve_de_bai import DAY, NB, anh, bang, chen, chu, gia, tu_dien, ve

sys.path.insert(0, str(DAY.parent))
from m5_examples import khoang_tin_cay, p_hoan_vi  # noqa: E402

TAM = Path(tempfile.mkdtemp())
LAM, HONG, XANH, DO, XAM, MUC, VANG = "#2563eb", "#db2777", "#16a34a", "#dc2626", "#cbd5e1", "#0f172a", "#f59e0b"
plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans"})


# ---------------- Công cụ vẽ ----------------

def khung(rong, cao):
    return plt.subplots(figsize=(rong / 100, cao / 100), dpi=200)


def thanh_anh(fig, ten, rong):
    p = TAM / f"{ten}.png"
    fig.savefig(p)
    plt.close(fig)
    return anh(p, rong=rong)


def luu_hinh(fig, ten):
    """Lưu thẳng một hình tự vẽ (không theo khuôn Có gì -> Cần ra gì)."""
    fig.savefig(DAY / f"{ten}.png", dpi=200)
    plt.close(fig)


def so(v):
    return f"{round(float(v), 2):g}".replace(".", ",")


def truc(ax, lo, hi, vach=None):
    """Một trục số nằm ngang, không khung."""
    ax.set_xlim(lo, hi)
    ax.set_yticks([])
    for c in ("left", "right", "top"):
        ax.spines[c].set_visible(False)
    if vach is not None:
        ax.set_xticks(vach)


def cham(ax, ds, y=0.0, mau=LAM, co=130, buoc=0.32):
    """Chấm trên trục số; số giống nhau xếp chồng lên."""
    dem = {}
    for x in ds:
        k = dem.get(x, 0)
        dem[x] = k + 1
        ax.scatter(x, y + k * buoc, s=co, color=mau, zorder=3, edgecolor="white")


def day_so(ten, ds, lo, hi, rong=380, cao=125, mau=LAM, giua=None, tb=None, tay=False, nhan=True):
    fig, ax = khung(rong, cao)
    truc(ax, lo, hi, sorted(set(ds)) if nhan else [])
    cham(ax, ds, 0.25, mau)
    dinh = 0.25 + 0.32 * max(ds.count(x) for x in ds)
    if tb is not None:
        ax.scatter(tb, -0.12, marker="^", s=240, color=VANG, zorder=4, clip_on=False)
    if tay:
        m = statistics.mean(ds)
        for i, x in enumerate(sorted(ds)):
            if x != m:
                y = dinh + 0.16 * i
                ax.plot([m, x], [y, y], color=VANG, linewidth=3)
                ax.plot([x, x], [0.25, y], color=VANG, linewidth=1, linestyle=":")
        ax.axvline(m, color=MUC, linewidth=1.5, linestyle="--")
        dinh += 0.16 * len(ds)
    if giua is not None:
        ax.axvline(giua, color=XANH, linewidth=3)
    ax.set_ylim(-0.25, dinh + 0.15)
    fig.tight_layout(pad=0.3)
    return thanh_anh(fig, ten, rong)


def hai_nhom(ten, a, b, ten_a, ten_b, lo, hi, rong=400, cao=190, vach_tb=True):
    fig, ax = khung(rong, cao)
    truc(ax, lo, hi, sorted(set(a + b)))
    for y, ds, mau, t in [(1.1, a, HONG, ten_a), (0.2, b, LAM, ten_b)]:
        cham(ax, ds, y, mau, buoc=0.22)
        ax.text(lo + (hi - lo) * 0.01, y + 0.27, t, color=mau, fontweight="bold")
        if vach_tb:
            m = statistics.mean(ds)
            ax.plot([m, m], [y - 0.2, y + 0.2], color=mau, linewidth=4)
    ax.set_ylim(-0.2, 1.75)
    fig.tight_layout(pad=0.3)
    return thanh_anh(fig, ten, rong)


def khoang(ten, thap, cao_, giua, lo, hi, rong=380, cao=110, nhan=True):
    """Một khoảng: thanh ngang trên trục số, chấm ở giữa."""
    fig, ax = khung(rong, cao)
    truc(ax, lo, hi, [round(thap), round(giua), round(cao_)] if nhan else [])
    ax.plot([thap, cao_], [0.5, 0.5], color=XANH, linewidth=9, solid_capstyle="butt")
    for x in (thap, cao_):
        ax.plot([x, x], [0.2, 0.8], color=XANH, linewidth=3)
    ax.scatter(giua, 0.5, s=150, color=MUC, zorder=3)
    ax.set_ylim(0, 1)
    fig.tight_layout(pad=0.3)
    return thanh_anh(fig, ten, rong)


def nhieu_khoang(ten, cac, that, rong=390, cao=250):
    fig, ax = khung(rong, cao)
    lo, hi = min(c[0] for c in cac), max(c[1] for c in cac)
    truc(ax, min(lo, that) - 1, max(hi, that) + 1, [that])
    for i, (t, c, m) in enumerate(cac):
        mau = LAM if t <= that <= c else DO
        ax.plot([t, c], [i, i], color=mau, linewidth=4)
        ax.scatter(m, i, s=35, color=mau, zorder=3)
    ax.axvline(that, color=MUC, linestyle="--", linewidth=2)
    ax.set_xticklabels([f"số thật {that}"])
    ax.set_ylim(-0.8, len(cac) - 0.2)
    fig.tight_layout(pad=0.3)
    return thanh_anh(fig, ten, rong)


def nguoi(ten, tong, xem, cot, rong=330, cao=190):
    """Mỗi chấm là một người; chấm vàng là người được hỏi."""
    fig, ax = khung(rong, cao)
    chon = set(np.random.default_rng(2).choice(tong, xem, replace=False).tolist())
    for i in range(tong):
        ax.scatter(i % cot, -(i // cot), s=150, color=VANG if i in chon else XAM, edgecolor=MUC if i in chon else XAM)
    ax.axis("off")
    ax.margins(0.07, 0.12)
    fig.tight_layout(pad=0.2)
    return thanh_anh(fig, ten, rong)


def vai_don(ten_file, tren, duoi, tieu_de):
    """Vòng lớn = tất cả; vòng nhỏ = phần ta đã thấy."""
    fig, ax = khung(640, 420)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 66)
    ax.axis("off")
    ax.add_patch(Ellipse((50, 30), 92, 59, facecolor="#dbeafe", edgecolor=LAM, linewidth=2))
    ax.add_patch(Circle((50, 22), 20, color="#fde68a", ec=VANG, linewidth=2))
    ax.text(50, 63, tieu_de, ha="center", fontsize=17, fontweight="bold", color=MUC)
    ax.text(50, 50, tren, ha="center", va="center", fontsize=15, color="#1e3a8a")
    ax.text(50, 22, duoi, ha="center", va="center", fontsize=14, color=MUC, fontweight="bold")
    fig.tight_layout(pad=0.2)
    luu_hinh(fig, ten_file)


# ---------------- p-value: hình ý chính của Bài 5.4b ----------------

def hinh_p():
    """2000 chênh lệch khi xáo nhãn (dữ liệu mùa sale), tô phần xa bằng hoặc hơn chênh thật."""
    df = pd.read_csv(DAY.parent / "data" / "ban_hang.csv")
    dt = df["so_luong"] * df["don_gia"]
    sale = df["ngay"].str[5:7].astype(int) >= 11
    a, b = dt[sale], dt[~sale]
    that = a.mean() - b.mean()
    from m5_examples import chenh_khi_xao

    chenh = np.array(chenh_khi_xao(a, b, 2000, 0))
    xa = np.abs(chenh) >= abs(that)
    rong_cot = that / 4
    k = math.ceil(np.abs(chenh).max() / rong_cot) + 1
    bin_ = np.arange(-k, k + 1) * rong_cot
    dem, mep = np.histogram(chenh, bins=bin_)
    fig, ax = khung(720, 560)
    ngoai = (mep[:-1] >= that - 1e-9) | (mep[1:] <= -that + 1e-9)
    ax.bar(mep[:-1], dem, width=rong_cot * 0.92, align="edge", color=[VANG if n else XAM for n in ngoai])
    cao = dem.max()
    ax.axvline(that, color=DO, linewidth=3)
    ax.axvline(-that, color=DO, linewidth=2.5, linestyle="--")
    ax.text(that + 6, cao * 0.93, f"chênh thật\n{that:.0f} nghìn", color=DO, fontsize=14, fontweight="bold")
    ax.text(-that - 6, cao * 0.93, f"đối xứng\n-{that:.0f}", color=DO, fontsize=14, ha="right")
    ax.set_xlim(-3 * that, 3 * that)
    ax.set_ylim(0, cao * 1.15)
    ax.set_yticks([])
    for c in ("left", "right", "top"):
        ax.spines[c].set_visible(False)
    ax.set_xlabel("Chênh lệch khi xáo nhãn (nghìn đồng)", fontsize=14)
    ax.set_title(f"p = phần tô vàng = {int(xa.sum())} / 2000 lần xáo, khoảng {so(xa.mean())}", fontsize=15, fontweight="bold")
    # hình nhỏ: vai của 656 đơn
    ins = ax.inset_axes([0.0, 0.3, 0.25, 0.42])
    ins.set_xlim(0, 10)
    ins.set_ylim(0, 10)
    ins.set_aspect("equal")
    ins.axis("off")
    ins.add_patch(Circle((5, 5), 4.9, color="#dbeafe", ec=LAM))
    ins.add_patch(Circle((5, 3.6), 2.9, color="#fde68a", ec=VANG))
    ins.text(5, 8.2, "mọi đơn", ha="center", fontsize=11)
    ins.text(5, 3.6, "656 đơn\nđã thấy", ha="center", va="center", fontsize=10, fontweight="bold")
    fig.tight_layout(pad=0.4)
    luu_hinh(fig, "m5_p_dem")


hinh_p()
vai_don("m5_vai_53", "MỌI ĐƠN của quán\n(kể cả đơn chưa có): TỔNG THỂ", "656 đơn\nta đã thấy\n= MẪU", "Ở bài này, 656 đơn là mẫu")
vai_don("m5_vai_54", "MỌI ĐƠN của quán, mùa sale\nvà tháng thường: TỔNG THỂ", "656 đơn đã thấy\n158 sale, 498 khác\n= MẪU", "Ở bài này, 656 đơn là mẫu")


# ---------------- Bước 3 của notebook và "Thử ngay" ----------------

# 5.1a: trung vị bằng tay
phut = [15, 4, 6, 5, 9, 7]
giua = statistics.median(phut)
ve("tn-5-1a", [chu("phút giao: " + ", ".join(map(str, phut))), day_so("t1", phut, 2, 17)],
   "xếp từ nhỏ tới lớn rồi tìm số đứng giữa", [chu("xếp: " + ", ".join(map(str, sorted(phut)))), gia(f"{giua:g}", "trung vị", to="xanh")],
   ("Ví dụ dãy khác", "Cần ra"))

# 5.1b: dãy nào trải rộng hơn
a, b = [4, 5, 5, 5, 6], [1, 3, 5, 7, 9]
ve("tn-5-1b", [day_so("t2a", a, 0, 10, tb=5, mau=HONG), day_so("t2b", b, 0, 10, tb=5)],
   "nhìn chấm nằm xa hay gần điểm giữa, không cần tính", [chu("hồng: dãy A\nxanh: dãy B"), gia('"B"', "dãy trải rộng hơn", to="xanh")],
   ("Ví dụ hai dãy khác", "Cần ra"))

# 5.2a: tổng thể và mẫu
ve("tn-5-2a", [nguoi("t3", 30, 5, 10), chu("lớp 30 bạn, cô hỏi 5 bạn\n(chấm vàng)")], "đâu là tất cả, đâu là phần hỏi được?",
   [tu_dien({"tong_the": 30, "mau": 5}, to="xanh")], ("Ví dụ: một lớp học", "Cần ra"))

# 5.2b: độ lệch chuẩn mẫu
cao_vd = [150, 160, 170]
ve("tn-5-2b", [day_so("t4", cao_vd, 142, 178, tay=True, cao=160)], "đo độ trải của mẫu, nhớ chia cho n - 1",
   [gia(so(statistics.stdev(cao_vd)), "s_mau", to="xanh")], ("Ví dụ: chiều cao 3 bạn", "Cần ra"))

# 5.3a: muốn sai số chuẩn còn một nửa
s, n = 20, 25
ve("tn-5-3a", [khoang("t5a", 50 - s / n ** 0.5, 50 + s / n ** 0.5, 50, 40, 60, nhan=False), chu(f"mẫu {n} đơn: nhảy {so(s / n ** 0.5)}")],
   "muốn tay nhảy ngắn còn một nửa: cần mẫu bao nhiêu đơn?",
   [khoang("t5b", 50 - s / n ** 0.5 / 2, 50 + s / n ** 0.5 / 2, 50, 40, 60, nhan=False), gia(n * 4, "số đơn cần có", to="xanh")],
   ("Ví dụ: đang có 25 đơn", "Cần ra"))

# 5.3b: chọn câu đọc đúng khoảng
ve("tn-5-3b", [khoang("t6", 40, 60, 50, 30, 70), chu("khoảng 95%: 40 tới 60\ncủa trung bình một đơn")],
   "đọc 3 câu trong sổ, chọn câu hiểu đúng khoảng này", [chu("chon = 1\nchon = 2\nchon = 3"), gia("?", "bạn chọn", to="vang")],
   ("Ví dụ một khoảng", "Cần ra"))

# 5.4a: p là một phép đếm
chenh_xao = [-4, -3, -2, -2, -1, -1, -1, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4]
that = 4
dat = [c for c in chenh_xao if abs(c) >= that - 1]
fig, ax = khung(420, 190)
truc(ax, -5, 5, list(range(-4, 5)))
dem = {}
for c in chenh_xao:
    k = dem.get(c, 0)
    dem[c] = k + 1
    ax.scatter(c, 0.3 + 0.3 * k, s=110, color=VANG if abs(c) >= 3 else XAM, edgecolor=MUC if abs(c) >= 3 else XAM)
for x, ls in [(3, "-"), (-3, "--")]:
    ax.axvline(x, color=DO, linewidth=2, linestyle=ls)
ax.set_ylim(0, 1.75)
fig.tight_layout(pad=0.3)
so_dat = sum(abs(c) >= 3 for c in chenh_xao)
ve("tn-5-4a", [thanh_anh(fig, "t7", 420), chu(f"{len(chenh_xao)} lần xáo, chênh thật = 3")],
   "đếm chấm xa bằng hoặc hơn chênh thật, ở cả hai phía; lấy tỉ lệ",
   [chu(f"đạt: {so_dat} chấm vàng"), gia(so(so_dat / len(chenh_xao)), "p", to="xanh")], ("Ví dụ: 20 lần xáo", "Cần ra"))

# 5.4b: viết kết luận từ chênh và p (ví dụ là trường hợp ngược lại với đề)
fig, ax = khung(400, 180)
x = np.random.default_rng(1).normal(0, 28, 400)
ax.hist(x, bins=np.arange(-130, 131, 10), color=XAM)
ax.axvline(90, color=DO, linewidth=3)
ax.text(86, 45, "chênh thật", color=DO, ha="right", fontsize=13)
truc(ax, -130, 130, [-90, 0, 90])
fig.tight_layout(pad=0.3)
ve("tn-5-4b", [thanh_anh(fig, "t8", 400), chu("chênh 90 nghìn, p = 0.01\n(may rủi hiếm khi làm được)")],
   "chọn câu kết luận đúng mức bằng chứng",
   [chu("có bằng chứng hai nhóm\nkhác nhau, chênh khoảng\n90 nghìn", "câu kết luận")], ("Ví dụ: trường hợp khác", "Cần ra"))


# ---------------- Bài tập 1-5 của Module ----------------

# Bài 1
ds = [2, 5, 8]
v1 = day_so("b1", ds, 0, 10, tay=True, cao=160)
r1 = gia(so(statistics.stdev(ds)), "độ lệch chuẩn mẫu", to="xanh")
ve("bt-5-1", [chu("ds = [2, 5, 8]"), v1], "đo khoảng cách thường thấy tới trung bình, chia cho n - 1", [r1])

# Bài 2
cot = pd.Series([2, 3, 4, 11])
kq2 = {"trung_binh": float(cot.mean()), "trung_vi": float(cot.median()), "do_lech_chuan": round(float(cot.std()), 2)}
v2 = day_so("b2", cot.tolist(), 0, 13, tb=kq2["trung_binh"], giua=kq2["trung_vi"])
r2 = tu_dien(kq2, "dict trả về", to="xanh")
ve("bt-5-2", [chu("cot = 2, 3, 4, 11"), v2, chu("tam giác vàng: điểm cân bằng\nvạch xanh: số đứng giữa")],
   "tóm tắt cột bằng ba con số", [r2])
ve("bt-5-1-2", [v1, v2], "Bài 1: đo độ trải của mẫu.\nBài 2: ba số tóm tắt một cột", [r1, r2], doc=False)

# Bài 3
hang = [["Đồ chơi", 200], ["Văn phòng", 90], ["Đồ chơi", 260], ["Đồ chơi", 240], ["Văn phòng", 70], ["Đồ chơi", 300]]
chon = pd.Series([v for t, v in hang if t == "Đồ chơi"])
thap, cao_ = khoang_tin_cay(chon)
t3 = bang(["danh_muc", "doanh_thu"], hang, to_hang={i: "vang" if h[0] == "Đồ chơi" else "xam" for i, h in enumerate(hang)})
r3 = [khoang("b3", thap, cao_, chon.mean(), thap - 30, cao_ + 30), chu(f"trả về ({thap:.1f}, {cao_:.1f})")]
ve("bt-5-3", [t3], 'khoảng 95% cho trung bình một đơn "Đồ chơi"', r3, doc=False)


# Bài 4
def mo_phong(seed, so_lan=10, n=5):
    rng = np.random.default_rng(seed)
    ra = []
    for _ in range(so_lan):
        mau = pd.Series(rng.normal(50, 10, n))
        t, c = khoang_tin_cay(mau)
        ra.append((t, c, mau.mean()))
    return ra


seed = next(k for k in range(100) if sum(t <= 50 <= c for t, c, _ in mo_phong(k)) == 8)
cac = mo_phong(seed)
trung = sum(t <= 50 <= c for t, c, _ in cac)
v4 = nhieu_khoang("b4", cac, 50)
r4 = gia(so(trung / len(cac)), "tỉ lệ khoảng chứa 50", to="xanh")
ve("bt-5-4", [v4, chu("10 lần rút, mỗi lần một khoảng\nxanh: chứa 50, đỏ: trượt")], "đếm xem bao nhiêu phần khoảng chứa số thật", [r4])
ve("bt-5-3-4", [khoang("b3b", thap, cao_, chon.mean(), thap - 30, cao_ + 30, rong=350), nhieu_khoang("b4b", cac, 50, rong=350, cao=200)],
   "Bài 3: một khoảng cho một danh mục.\nBài 4: tỉ lệ khoảng trúng",
   [chu(f"({thap:.1f}, {cao_:.1f})", "Bài 3"), gia(so(trung / len(cac)), "Bài 4", to="xanh")], doc=False)

# Bài 5
sale, khac = pd.Series([50, 70, 60]), pd.Series([40, 30, 50])
chenh5, p5 = float(sale.mean() - khac.mean()), p_hoan_vi(sale, khac)
v5 = hai_nhom("b5", sale.tolist(), khac.tolist(), "tháng 11, 12", "tháng khác", 20, 80)
ve("bt-5-5", [v5, chu("mỗi chấm: doanh thu một đơn\nvạch đứng: trung bình nhóm")], "hai trung bình chênh bao nhiêu, may rủi có làm được không?",
   [gia(f"{chenh5:g}", "chenh", to="xanh"), gia(so(p5), "p", to="xanh")])

# Thử thách: viết kết luận
ve("bt-5-tt", [tu_dien({"chênh": "... nghìn đồng", "p": "..."}, "số từ Bài tập 5")], "viết cho người chưa học thống kê",
   [chu("1. Đơn mùa sale hơn ... mỗi đơn.\n2. p khoảng ...\n3. Kết luận: ... bằng chứng ...\n4. Nên làm tiếp: ...", "báo cáo 3-4 câu")])


# ---------------- Chèn vào notebook ----------------

chen("bai-5-1", "trung_vi_tay", "tn-5-1a", "Dãy phút giao chưa xếp, cần ra số đứng giữa", "Tìm **trung vị** của thời gian giao hàng.")
chen("bai-5-1", "rong_hon", "tn-5-1b", "Hai hàng chấm, cần ra tên hàng trải rộng hơn", "Cho biết **dãy nào trải rộng hơn**.")
chen("bai-5-2", "tong_the = None", "tn-5-2a", "Ba mươi chấm, năm chấm vàng, cần ra tổng thể và mẫu", "Ghi số người của **tổng thể** và của **mẫu**.")
chen("bai-5-2", "s_mau", "tn-5-2b", "Ba chiều cao trên trục số, cần ra độ lệch chuẩn mẫu", "Tính **độ lệch chuẩn mẫu** của dãy chiều cao.")
chen("bai-5-3", "n_moi", "tn-5-3a", "Một tay nhảy, cần tay ngắn còn một nửa và cỡ mẫu mới", "Tìm **cỡ mẫu** làm sai số chuẩn còn một nửa.")
chen("bai-5-3", "chon = None", "tn-5-3b", "Một khoảng trên trục số và ba lựa chọn", "Chọn **câu đọc đúng** khoảng tin cậy.")
chen("bai-5-4", "p_cua_toi", "tn-5-4a", "Hai mươi chấm chênh lệch, các chấm xa tô vàng, cần ra p", "Tính **p** từ số lần đạt và tổng số lần xáo.")
chen("bai-5-4", "ket_luan", "tn-5-4b", "Ví dụ chênh lệch nằm xa đám xáo và câu kết luận", "Chọn **câu kết luận** đúng.")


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


cap_nhat_bai_tap(5)
print("xong Module 5")
