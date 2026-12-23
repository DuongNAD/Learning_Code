"""Hình đề bài Module 4: "Thử ngay", việc tự làm ở Bước 3, 5 bài tập và hình "thêm từng dòng".

Chạy lại: PYTHONUTF8=1 python de_bai_m4.py
(vẽ hình, chèn vào bai-4-1, bai-4-2 và làm mới hình trong bai-tap-m4.ipynb)

Biểu đồ đích được vẽ từ số liệu nhỏ tự đặt, tính bằng Python thường và lệnh vẽ khác bài học,
để file này không thành lời giải.
"""
import base64
import json
import sys
import tempfile
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cbook
from PIL import Image, ImageDraw, ImageOps

from ve_de_bai import DAY, NB, S, _f, _Khoi, anh, bang, chen, chu, day, gia, ve

TAM = Path(tempfile.mkdtemp())
CAU = "**Việc cần làm trông như hình dưới** (số trong hình là ví dụ hoặc số của ô này)."
plt.rcParams.update({"font.size": 12, "font.family": "Segoe UI"})


def ngang(*ks, cach=26):
    """Xếp nhiều khối cạnh nhau."""
    def v(d, x, y):
        for k in ks:
            k.ve(d, x, y)
            x += k.w + cach
    return _Khoi(sum(k.w for k in ks) + cach * (len(ks) - 1), max(k.h for k in ks), v)


def hinh(ten_file, ve_truc, ten="", rong=330, co=(3.9, 2.8), tieu_de="", x="", y=""):
    """Vẽ một biểu đồ đích ra file tạm rồi trả về khối ảnh."""
    fig, ax = plt.subplots(figsize=co)
    ve_truc(ax)
    ax.set_title(tieu_de, fontweight="bold", fontsize=12)
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    fig.tight_layout()
    p = TAM / f"{ten_file}.png"
    fig.savefig(p, dpi=200)
    plt.close(fig)
    return anh(p, ten, rong)


def cot(ten, gia_tri, mau="#2563eb"):
    return lambda ax: ax.bar(ten, gia_tri, color=mau)


def dem_ngan(so):
    """Histogram 10 ngăn, tính sẵn rồi vẽ bằng cột sát nhau."""
    cao, mep = np.histogram(so, bins=10)
    return lambda ax: ax.bar(mep[:-1], cao, width=np.diff(mep), align="edge", color="#2563eb", edgecolor="white")


def duong(ten, gia_tri):
    return lambda ax: ax.plot(ten, gia_tri, marker="o", color="#2563eb", linewidth=2.5)


def cham(xs, ys):
    return lambda ax: (ax.plot(xs, ys, "o", markersize=11, color="#2563eb"), ax.margins(0.15))


def hop(nhom):
    """Box plot từ các mốc tính sẵn."""
    moc = []
    for ten, so in nhom.items():
        m = cbook.boxplot_stats(so)[0]
        m["label"] = ten
        moc.append(m)
    return lambda ax: ax.bxp(moc)


def cong_theo(khoa, so):
    tong = {}
    for k, s in zip(khoa, so):
        tong[k] = tong.get(k, 0) + s
    return tong


# ---------- việc tự làm ở Bước 3 ----------
def hinh_thu_ngay():
    ngay, khach = ["T2", "T3", "T4", "T5", "T6"], [20, 25, 22, 30, 41]
    ve("tn-4-1a", [day(ngay, "ngay", to="lam"), day(khach, "khach", to="lam")],
       "cho thấy số khách đổi thế nào qua các ngày",
       [hinh("a", duong(ngay, khach), "trên vùng vẽ ax2", 370)])

    diem = [15, 35, 38, 55, 58, 62, 71, 77, 90, 100]
    cao, mep = np.histogram(diem, bins=5)
    ve("tn-4-1b", [day(diem[:5], "diem (10 điểm thi)", to="lam"), day(diem[5:], to="lam")],
       "đếm điểm rơi vào 5 ngăn rộng bằng nhau",
       [hinh("b", lambda ax: ax.bar(mep[:-1], cao, width=np.diff(mep), align="edge", color="#2563eb", edgecolor="white"),
             "trên vùng vẽ ax3", 370)])

    ky_hieu = [
        ("cot", cot(["a", "b", "c"], [3, 5, 2])),
        ("duong", duong([1, 2, 3, 4], [2, 3, 2.5, 5])),
        ("histogram", dem_ngan([1, 2, 2, 3, 3, 3, 4, 4, 5, 6, 8, 10])),
        ("phan_tan", cham([1, 2, 3, 4, 5], [2, 1, 4, 3, 5])),
    ]

    def bon_hinh(cap):
        return ngang(*[hinh(f"k{t}", f, t, 150, (2, 1.6)) for t, f in cap], cach=16)

    ve("tn-4-1c", [chu('"Một đơn thường đáng\n bao nhiêu tiền?"', "câu hỏi"),
                   day([96, 450, 270, 2900], "doanh thu từng đơn", to="lam")],
       "chọn loại hình trả lời được câu hỏi",
       [bon_hinh(ky_hieu[:2]), bon_hinh(ky_hieu[2:]), gia('loai = "?"')])

    q1, q2 = [20, 22, 25, 27, 30, 31], [10, 18, 25, 33, 40, 70]
    ve("tn-4-1c2", [day(q1, "quan_1", to="lam"), day(q2, "quan_2", to="hong")],
       "mỗi cửa hàng một hộp, cùng một hình",
       [hinh("c2", hop({"quan_1": q1, "quan_2": q2}), "trên vùng vẽ ax5", 370)])

    mon, so_ly = ["Trà sữa", "Cà phê"], [42, 30]
    ve("tn-4-2a", [bang(["mon", "so_ly"], [list(r) for r in zip(mon, so_ly)], "dữ liệu")],
       "vẽ cột, ghi đủ chữ, rồi lưu thành ảnh mon.png",
       [hinh("d", cot(mon, so_ly), "trên vùng vẽ ax2", 340, tieu_de="Trà sữa bán nhiều hơn Cà phê",
             x="Món", y="Số bán (ly)")])

    def cat(ax):
        ax.bar(["A", "B"], [120, 100], color=["#2563eb", "#f59e0b"])
        ax.set_ylim(80, 125)

    ve("tn-4-2b", [hinh("e", cat, "trục đứng bắt đầu từ 80", 370, tieu_de="A: 120    B: 100")],
       "trên hình, cột B cao bằng mấy phần cột A?", [gia("ti_le = ?")])


# ---------- 5 bài tập ----------
SO_LUONG = [1, 2, 2, 3, 3, 5]
DM = [["Sách", 120], ["Điện tử", 500], ["Sách", 80], ["Gia dụng", 300], ["Điện tử", 400]]
NGAY = [["2025-01-05", 200], ["2025-01-20", 100], ["2025-02-11", 150], ["2025-03-02", 400]]
KHACH = [["K1", 100], ["K2", 500], ["K1", 200], ["K3", 50], ["K1", 100]]
HOP = {"Sách": [60, 90, 120, 150], "Điện tử": [220, 480, 650, 890]}


def hinh_bt_1(ten, rong=360, so=SO_LUONG, tieu_de="Đa số đơn mua 1-3 cái"):
    return hinh("1", dem_ngan(so), ten, rong, tieu_de=tieu_de,
                x="Số lượng một đơn (cái)", y="Số đơn")


def hinh_bt_2(ten, rong=360, dm=DM):
    tong = sorted(cong_theo(*zip(*dm)).items(), key=lambda p: -p[1])
    return hinh("2", cot(*zip(*tong)), ten, rong, tieu_de="Điện tử thu nhiều nhất",
                x="Danh mục", y="Doanh thu (nghìn đồng)")


def hinh_bt_3(ten, rong=360, ngay=NGAY):
    tong = cong_theo([n.split("-")[-2] for n, _ in ngay], [s for _, s in ngay])
    return hinh("3", duong(list(tong), list(tong.values())), ten, rong,
                tieu_de=f"Tháng {max(tong, key=tong.get)} thu cao nhất",
                x="Tháng", y="Doanh thu (nghìn đồng)")


def theo_khach():
    tong = cong_theo(*zip(*KHACH))
    so = cong_theo([k for k, _ in KHACH], [1] * len(KHACH))
    return [[k, so[k], tong[k]] for k in sorted(tong)]


def hinh_bt_4(ten, rong=320):
    t = theo_khach()

    def v(ax):
        cham([r[1] for r in t], [r[2] for r in t])(ax)
        for k, a, b in t:
            ax.annotate(k, (a, b), xytext=(8, -4), textcoords="offset points")
        ax.set_xticks([1, 2, 3])

    return hinh("4", v, ten, rong, tieu_de="Khách đặt nhiều, chi nhiều?",
                x="Số đơn của khách (đơn)", y="Tổng chi (nghìn đồng)")


def hinh_bt_5(ten, rong=360, nhom=HOP):
    return hinh("5", hop(nhom), ten, rong, tieu_de="Đơn Điện tử đắt hơn",
                x="Danh mục", y="Doanh thu một đơn (nghìn đồng)")


def hai_hinh(ten, trai, phai):
    """Hình cho slide gộp hai bài: chỉ có hai biểu đồ đích, để chữ trong hình đủ lớn."""
    k = ngang(trai, phai, cach=40)
    im = Image.new("RGB", (int((k.w + 60) * S), int((k.h + 96) * S)), "#ffffff")
    d = ImageDraw.Draw(im)
    d.text((30 * S, 20 * S), "Cần vẽ ra hai hình này", font=_f(22, True), fill="#15803d")
    k.ve(d, 30, 66)
    im.save(DAY / f"{ten}.png", optimize=True)


def hinh_bai_tap():
    ve("bt-4-1", [day(SO_LUONG, "cột so_luong (mỗi ô một đơn)", to="lam")],
       "đếm đơn theo số cái mua, chia 10 ngăn", [hinh_bt_1("ax")])
    ve("bt-4-2", [bang(["danh_muc", "doanh_thu"], DM, "bang", to_cot={0: "lam"})],
       "gộp tiền theo danh mục, cao nhất đứng trái", [hinh_bt_2("ax")])
    ve("bt-4-3", [bang(["ngay", "doanh_thu"], NGAY, "bang", to_cot={0: "lam"})],
       "gộp tiền theo tháng, đi từ tháng đầu tới cuối", [hinh_bt_3("ax")])
    don = bang(["ma_kh", "doanh_thu"], KHACH, "bang: mỗi hàng một đơn", to_cot={0: "lam"})
    giua = bang(["ma_kh", "số đơn", "tổng chi"], theo_khach(), "bảng ở giữa: mỗi hàng một khách",
                to_cot={1: "vang", 2: "xanh"})
    ve("bt-4-4", [ngang(don, bang(["khách", "số đơn", "tổng chi"], theo_khach(), "bảng ở giữa", to_cot={1: "vang", 2: "xanh"}), cach=18)],
       "mỗi khách thành một chấm", [hinh_bt_4("ax")], doc=False)
    ve("bt-4-4a", [don], "gom lại: mỗi khách một hàng", [giua], nhan=("Có gì", "Bảng ở giữa"))
    dong = [[t, s] for t, ss in HOP.items() for s in ss]
    ve("bt-4-5", [bang(["danh_muc", "doanh_thu"], dong, "bang",
                       to_hang={i: "lam" if t == "Sách" else "hong" for i, (t, _) in enumerate(dong)})],
       "mỗi danh mục một hộp, ghi tên dưới hộp", [hinh_bt_5("ax")])

    gop = [[1, "Sách", 60], [2, "Sách", 90], [2, "Điện tử", 220], [3, "Điện tử", 480]]
    nhom = {t: [s for _, d, s in gop if d == t] for t in ("Sách", "Điện tử")}
    hai_hinh("bt-4-1-5", hinh_bt_1("Bài tập 1", 400, [r[0] for r in gop], "Đa số đơn mua 2 cái"),
             hinh_bt_5("Bài tập 5", 400, nhom))
    gop = [["01-05", "Sách", 200], ["01-20", "Điện tử", 500], ["02-11", "Sách", 150], ["03-02", "Điện tử", 400]]
    hai_hinh("bt-4-2-3", hinh_bt_2("Bài tập 2", 400, [r[1:] for r in gop]),
             hinh_bt_3("Bài tập 3", 400, [[r[0], r[2]] for r in gop]))
    ve("bt-4-4-slide", [bang(["khách", "số đơn", "tổng chi"], theo_khach(), "mỗi khách một hàng",
                             to_cot={1: "vang", 2: "xanh"})], "mỗi khách thành một chấm", [hinh_bt_4("ax", 400)])


# ---------- thêm từng dòng, hình đổi ra sao (Bài 4.1a) ----------
def hinh_tung_dong():
    sys.path.insert(0, str(DAY.parent))
    import m4_examples as m4
    fig = plt.figure(figsize=(11.2, 6.3), layout="constrained")
    ten = ["1. Dòng 22: vẽ cột", "2. Thêm dòng 23-24: tiêu đề", "3. Thêm dòng 25-26: nhãn trục",
           "4. Thêm dòng 27: xoay tên"]
    for i, (o, t) in enumerate(zip(fig.subfigures(2, 2).flat, ten)):
        ax = o.subplots()
        m4.ve_so_don(m4.df, ax)
        o.suptitle(t, fontsize=15, fontweight="bold", color="#1d4ed8")
        if i < 1:
            ax.set_title("")
        if i < 2:
            ax.set_xlabel("")
            ax.set_ylabel("")
        if i < 3:
            ax.tick_params(axis="x", labelrotation=0)
    fig.savefig(DAY / "m4-them-tung-dong.png", dpi=150)
    plt.close(fig)
    im = ImageOps.expand(Image.open(DAY / "m4-them-tung-dong.png").convert("RGB"), (150, 90), "white")
    im.save(DAY / "m4-them-tung-dong.png", optimize=True)


HINH_NB = [
    ("bai-4-1", "ax2 = None", "tn-4-1a", "Số khách theo ngày và biểu đồ đường cần vẽ"),
    ("bai-4-1", "ax3 = None", "tn-4-1b", "Mười điểm thi và histogram 5 ngăn cần vẽ"),
    ("bai-4-1", "loai = None", "tn-4-1c", "Câu hỏi về tiền một đơn và bốn loại hình để chọn"),
    ("bai-4-1", "ax5 = None", "tn-4-1c2", "Hai dãy số và biểu đồ hai hộp cần vẽ"),
    ("bai-4-2", "ax2 = None", "tn-4-2a", "Bảng món, biểu đồ cột đủ chữ và file ảnh cần có"),
    ("bai-4-2", "ti_le = None", "tn-4-2b", "Biểu đồ cột bị cắt trục, cần tính tỉ lệ hai chiều cao nhìn thấy"),
]


def lam_moi_bai_tap():
    """Thay ảnh trong các ô có metadata hinh của bai-tap-m4.ipynb."""
    p = NB / "bai-tap-m4.ipynb"
    if not p.exists():
        return
    nb = json.loads(p.read_text(encoding="utf-8"))
    for c in nb["cells"]:
        h = c.get("metadata", {}).get("hinh")
        if h:
            dau = "".join(c["source"]).split("data:image/png;base64,")[0]
            b64 = base64.b64encode((DAY / f"{h}.png").read_bytes()).decode()
            c["source"] = f"{dau}data:image/png;base64,{b64})".splitlines(keepends=True)
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    hinh_thu_ngay()
    hinh_bai_tap()
    hinh_tung_dong()
    for nb, o, h, mo_ta in HINH_NB:
        chen(nb, o, h, mo_ta, CAU)
    lam_moi_bai_tap()
