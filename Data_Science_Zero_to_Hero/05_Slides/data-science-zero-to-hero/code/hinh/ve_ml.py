"""Hình riêng cho Module 9, 10, 11: hàng khách, trục 0-1, băng chuyền, chấm điểm, bản đồ đề.

Dùng chung cho de_bai_m9.py, de_bai_m10.py, de_bai_m11.py. Vẽ bằng matplotlib,
mỗi hàm trả về một khối để đưa vào ve() hoặc lưu thẳng bằng luu().
Cỡ rong, cao tính theo cùng đơn vị với ve_de_bai (chữ 14 pt tương đương chữ 19 của công cụ).
"""
import base64
import json
import tempfile
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch
from PIL import Image

from ve_de_bai import DAY, MAU, MUC, NB, NHAT, VIEN, anh

plt.rcParams.update({"font.family": "Segoe UI", "text.color": MUC, "axes.edgecolor": VIEN,
                     "axes.labelcolor": MUC, "xtick.color": NHAT, "ytick.color": NHAT})
TAM = Path(tempfile.mkdtemp())
DAM = {"xanh": "#16a34a", "vang": "#f59e0b", "xam": "#94a3b8", "lam": "#2563eb", "hong": "#db2777"}
_dem = [0]


def tam(rong, cao):
    """Một tấm vẽ rỗng, tọa độ x từ 0 đến rong, y từ 0 (trên) đến cao."""
    fig = plt.figure(figsize=(rong / 100, cao / 100), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, rong)
    ax.set_ylim(cao, 0)
    ax.axis("off")
    return fig, ax


def khoi(fig, ten=""):
    """Đổi tấm vẽ thành khối cho ve()."""
    _dem[0] += 1
    p = TAM / f"{_dem[0]}.png"
    rong = fig.get_figwidth() * 100
    fig.savefig(p, dpi=200, facecolor="white")
    plt.close(fig)
    return anh(p, ten, rong=rong)


def luu(fig, ten):
    """Lưu thẳng thành code/hinh/<ten>.png."""
    p = DAY / f"{ten}.png"
    fig.savefig(p, dpi=200, facecolor="white")
    plt.close(fig)
    Image.open(p).convert("RGB").quantize(128).save(p, optimize=True)


def o(ax, x, y, w, h, t="", mau="trang", co=13, dam=False, vien=VIEN, day=1.2, chu=MUC):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=10",
                                fc=MAU.get(mau, mau), ec=vien, lw=day))
    if t != "":
        ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=co,
                fontweight="bold" if dam else "normal", color=chu, linespacing=1.3)


def chu(ax, x, y, t, co=13, dam=False, mau=MUC, ha="center", va="center"):
    ax.text(x, y, t, ha=ha, va=va, fontsize=co, fontweight="bold" if dam else "normal", color=mau, linespacing=1.3)


def mui(ax, x1, y1, x2, y2, mau="#2563eb", day=2.4):
    ax.annotate("", (x2, y2), (x1, y1), arrowprops={"arrowstyle": "-|>", "color": mau, "lw": day,
                                                     "shrinkA": 0, "shrinkB": 0, "mutation_scale": 16})


def nguoi(ax, x, y, mau, t):
    """Một khách: đầu tròn và thân, chữ nằm trên thân."""
    ax.add_patch(Circle((x, y - 16), 10, fc=MAU[mau], ec=DAM[mau], lw=1.6))
    o(ax, x - 18, y - 5, 36, 30, t, mau, 12, True, DAM[mau], 1.6)


def hang_khach(that, doan=None, khoanh=(), so=True, ten_hang=("thật", "đoán"), buoc=54, ten=""):
    """Hàng khách: 1 = đi (hồng), 0 = ở (xanh lam). khoanh = vị trí được đánh dấu vàng."""
    hang = [(ten_hang[0], that)] + ([(ten_hang[1], doan)] if doan is not None else [])
    trai = 62
    rong, cao = trai + buoc * len(that) + 6, 68 * len(hang) + (28 if so else 6)
    fig, ax = tam(rong, cao)
    for i in range(len(that)):
        cx = trai + buoc * i + buoc / 2
        if i in khoanh:
            o(ax, cx - 25, 2, 50, 68 * len(hang), "", "vang", vien=DAM["vang"], day=2.4)
        for h, (_, ds) in enumerate(hang):
            nguoi(ax, cx, 36 + 68 * h, "hong" if ds[i] == 1 else "lam", "đi" if ds[i] == 1 else "ở")
        if so:
            chu(ax, cx, cao - 12, str(i), 11, mau=NHAT)
    for h, (t, _) in enumerate(hang):
        chu(ax, 4, 36 + 68 * h, t, 13, True, ha="left")
    return khoi(fig, ten)


def truc_so(xac_suat, that=None, nguong=(), rong=480, ten="", nhan_nguong=None):
    """Trục từ 0 đến 1, mỗi khách một chấm; ngưỡng là vạch cam đứt nét."""
    cao = 150
    fig, ax = tam(rong, cao)
    def x(p):
        return 30 + p * (rong - 60)
    ax.plot([x(0), x(1)], [92, 92], color=NHAT, lw=2)
    for v in (0, 0.5, 1):
        ax.plot([x(v), x(v)], [86, 98], color=NHAT, lw=2)
        chu(ax, x(v), 116, f"{v:g}".replace(".", ","), 11, mau=NHAT)
    for i, p in enumerate(xac_suat):
        m = "vang" if that is None else ("hong" if that[i] == 1 else "lam")
        ax.add_patch(Circle((x(p), 92), 11, fc=DAM[m], ec="white", lw=1.5, zorder=3))
        chu(ax, x(p), 66, f"{p:g}".replace(".", ","), 12)
    for k, n in enumerate(nguong):
        ax.plot([x(n), x(n)], [30, 124], color="#ea580c", lw=2.6, ls=(0, (4, 2)), zorder=2)
        t = nhan_nguong[k] if nhan_nguong else f"ngưỡng {n:g}".replace(".", ",")
        chu(ax, x(n), 18, t, 12, True, "#c2410c")
    if that is not None:
        chu(ax, rong / 2, 140, "chấm hồng: đi thật      chấm xanh: ở lại", 11, mau=NHAT)
    return khoi(fig, ten)


def bang_chuyen(tram, rong=560, ten="", vao=None, ra=None):
    """Một dây chuyền: list trạm (tên, việc). vao/ra = chữ trước và sau dây chuyền."""
    n = len(tram)
    cao = 112 + (34 if vao else 0) + (34 if ra else 0)
    fig, ax = tam(rong, cao)
    y = 36 if vao else 4
    if vao:
        chu(ax, rong / 2, 16, vao, 12)
    ax.add_patch(FancyBboxPatch((4, y + 76), rong - 8, 16, boxstyle="round,pad=0,rounding_size=8", fc="#cbd5e1", ec=NHAT))
    for i in range(int((rong - 20) / 40) + 1):
        ax.add_patch(Circle((14 + i * 40, y + 96), 6, fc=NHAT, ec="none"))
    w = (rong - 8 - 30 * (n - 1)) / n
    for i, (t, viec) in enumerate(tram):
        x = 4 + i * (w + 30)
        o(ax, x, y, w, 72, "", "lam", vien=DAM["lam"], day=1.8)
        chu(ax, x + w / 2, y + 20, t, 13, True)
        chu(ax, x + w / 2, y + 50, viec, 11)
        if i < n - 1:
            mui(ax, x + w + 3, y + 36, x + w + 28, y + 36)
    if ra:
        chu(ax, rong / 2, y + 122, ra, 12)
    return khoi(fig, ten)


def hai_lan(lan_so, lan_chu, cuoi=None, rong=600, ten="", vao=("cột số", "cột chữ")):
    """Hai làn chạy song song rồi nhập lại. Mỗi làn là list chữ của các trạm."""
    fig, ax = tam(rong, 206)
    phai = 150 if cuoi else 30
    for k, (tramm, m, nhan) in enumerate([(lan_so, "lam", vao[0]), (lan_chu, "hong", vao[1])]):
        y = 8 + k * 112
        o(ax, 2, y, rong - phai - 20, 82, "", "#f1f5f9")
        chu(ax, 14, y + 16, "LÀN " + ("SỐ" if k == 0 else "CHỮ"), 11, True, DAM[m], ha="left")
        chu(ax, 14, y + 52, nhan, 12, ha="left")
        x0 = 116
        w = (rong - phai - 30 - x0 - 26 * (len(tramm) - 1)) / len(tramm)
        for i, t in enumerate(tramm):
            x = x0 + i * (w + 26)
            o(ax, x, y + 26, w, 48, t, m, 12, True, DAM[m], 1.6)
            mui(ax, x - (24 if i else 26), y + 50, x - 2, y + 50)
    if cuoi:
        o(ax, rong - 128, 66, 126, 74, cuoi, "xanh", 12, True, DAM["xanh"], 1.8)
        mui(ax, rong - phai - 16, 50, rong - 132, 88)
        mui(ax, rong - phai - 16, 162, rong - 132, 118)
    return khoi(fig, ten)


def cham(diem, nhan=None, tam_cum=(), rong=300, cao=250, ten="", tieu_de="", truc=("x", "y"),
         chu_diem=None, noi=None, khoanh=(), tam_cu=(), ghi_duong=None):
    """Chấm điểm: màu theo cụm (nhan), tâm là ngôi sao vàng, tâm cũ là sao xám.

    noi = với mỗi điểm, chỉ số tâm để kẻ đường tới; ghi_duong = chữ trên từng đường."""
    fig = plt.figure(figsize=(rong / 100, cao / 100), dpi=200)
    ax = fig.add_axes([0.19, 0.16, 0.77, 0.72])
    mau = ["lam", "hong", "xanh"]
    for i, (a, b) in enumerate(diem):
        m = "xam" if nhan is None else mau[nhan[i]]
        dang = "o" if nhan is None else "os^"[nhan[i]]
        if noi is not None:
            t = tam_cum[noi[i]]
            ax.plot([a, t[0]], [b, t[1]], color=VIEN, lw=1.4, zorder=1)
            if ghi_duong:
                ax.text((a + t[0]) / 2, (b + t[1]) / 2, ghi_duong[i], fontsize=11, ha="center", va="center",
                        bbox={"fc": "white", "ec": "none", "pad": 1})
        if i in khoanh:
            ax.scatter([a], [b], s=330, c=MAU["vang"], edgecolors=DAM["vang"], linewidths=2, zorder=2)
        ax.scatter([a], [b], s=80, marker=dang, c=DAM[m], zorder=3)
        if chu_diem:
            duoi = bool(tam_cum) and b < tam_cum[0][1]
            ax.annotate(chu_diem[i], (a, b), (7, -12 if duoi else 6), textcoords="offset points", fontsize=11)
    for t in tam_cu:
        ax.scatter([t[0]], [t[1]], s=200, marker="*", c=DAM["xam"], edgecolors=MUC, linewidths=0.8, zorder=4)
    for t in tam_cum:
        ax.scatter([t[0]], [t[1]], s=240, marker="*", c=DAM["vang"], edgecolors=MUC, linewidths=0.8, zorder=4)
    ax.margins(0.18)
    ax.set_xlabel(truc[0], fontsize=11, labelpad=1)
    ax.set_ylabel(truc[1], fontsize=11, labelpad=1)
    ax.tick_params(labelsize=10)
    if tieu_de:
        fig.suptitle(tieu_de, fontsize=13, fontweight="bold", y=0.985)
    return khoi(fig, ten)


def cot(gt, nhan, duong=None, vang=(), rong=360, cao=230, ten="", nhan_duong="", ghi=None):
    """Biểu đồ cột nhỏ; duong = vạch ngang (ví dụ trung bình); vang = cột cần nhìn."""
    fig = plt.figure(figsize=(rong / 100, cao / 100), dpi=200)
    ax = fig.add_axes([0.03, 0.13, 0.94, 0.85])
    ax.bar(range(len(gt)), gt, color=[DAM["vang"] if i in vang else "#64748b" for i in range(len(gt))], width=0.62)
    for i, v in enumerate(gt):
        ax.text(i, v + max(gt) * 0.02, ghi[i] if ghi else f"{v:g}".replace(".", ","), ha="center", va="bottom", fontsize=12)
    if duong is not None:
        ax.axhline(duong, color="#ea580c", lw=2.2, ls=(0, (4, 2)))
        ax.text(len(gt) - 0.45, max(gt) * 1.34, "- - " + nhan_duong, color="#c2410c", fontsize=12, fontweight="bold",
                ha="right", va="top")
    ax.set_xticks(range(len(gt)), nhan, fontsize=11)
    ax.set_yticks([])
    ax.set_ylim(0, max(gt) * (1.34 if duong is not None else 1.2))
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    return khoi(fig, ten)


def tong(ten, muc, hinh_nho):
    """Bản đồ 5 bài tập: muc = [(tên, việc)], hinh_nho = hàm vẽ nhỏ cho từng thẻ."""
    fig, ax = tam(1050, 500)
    w, h = 336, 236
    for i, ((t, viec), ve_nho) in enumerate(zip(muc, hinh_nho)):
        x = 8 + i * (w + 14) if i < 3 else 183 + (i - 3) * (w + 14)
        y = 8 if i < 3 else 256
        o(ax, x, y, w, h, "", "#f8fafc")
        o(ax, x + 12, y + 12, 34, 34, str(i + 1), "vang", 14, True)
        chu(ax, x + 58, y + 29, t, 15, True, ha="left")
        ve_nho(ax, x + 12, y + 56)
        chu(ax, x + w / 2, y + h - 34, viec, 12.5)
    luu(fig, ten)


def cap_nhat_so_tap(so):
    """Điền lại hình vào các ô chữ có metadata "hinh" của notebooks/<so>.ipynb."""
    p = NB / f"{so}.ipynb"
    if not p.exists():
        return
    nb = json.loads(p.read_text(encoding="utf-8"))
    for c in nb["cells"]:
        ten = c.get("metadata", {}).get("hinh")
        if ten:
            b64 = base64.b64encode((DAY / f"{ten}.png").read_bytes()).decode()
            c["source"] = [f"![{c['metadata']['mo_ta']}](data:image/png;base64,{b64})"]
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
