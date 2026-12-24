"""Vẽ mọi hình đề bài của Module 7 và chèn hình vào bai-7-1, 7-2, 7-3.

Chạy: python de_bai_m7.py. File này cũng cập nhật hình trong notebooks/bai-tap-m7.ipynb.
Kết quả trong hình được tính trên đúng vài hàng ví dụ, không viết hàm giải bài tập.
"""
import base64
import json
import statistics

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from PIL import Image, ImageDraw

from ve_de_bai import DAY, MAU, MUC, NB, S, VIEN, _f, anh, bang, chen, chu, day, gia, tu_dien, ve

T = None  # ô trống


def khung(d, x, y, w, h, mau="#f8fafc"):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], 12 * S, fill=mau, outline=VIEN, width=S)


def viet(d, x, y, t, co=20, dam=False, mau=MUC, neo="lm"):
    d.text((x * S, y * S), t, font=_f(co, dam), fill=mau, anchor=neo)


def mui_ten(d, x, y, w=44):
    d.line([(x * S, y * S), ((x + w - 14) * S, y * S)], fill="#2563eb", width=4 * S)
    d.polygon([((x + w) * S, y * S), ((x + w - 16) * S, (y - 10) * S), ((x + w - 16) * S, (y + 10) * S)], fill="#2563eb")


def luu(im, ten):
    im.quantize(96).save(DAY / f"{ten}.png", optimize=True)


def so_nguyen(v):
    """Để hình hiện 25000 thay vì 25000.0, và ô trống thay vì nan."""
    if pd.isna(v):
        return T
    return int(v) if float(v) == int(v) else float(v)


def dong(df, cot):
    return [[so_nguyen(v) if not isinstance(v, str) else v for v in h] for h in df[cot].astype(object).values.tolist()]


# ---------------- Bước 3 của notebook và "Thử ngay" ----------------

# 7.1a: đếm ô trống của cả bảng
b = pd.DataFrame({"mon": ["Trà đào", None, "Hồng trà"], "so_ly": [2, 1, None], "gia": [None, 30, 20]})
o = {(i, j): "vang" for i in range(3) for j in range(3) if pd.isna(b.iloc[i, j])}
ve("tn-7-1a", [bang(list(b), dong(b, list(b)), to_o=o)], "đếm ô trống của cả bảng, mọi cột cộng lại",
   [gia(int(b.isna().sum().sum()), "tong_o_trong", to="xanh")], ("Ví dụ bảng nhỏ", "Cần ra"))

# 7.1b: số cách viết, số nhà rộng bất thường
b = pd.DataFrame({"quan": ["Quận A", " Quận A", "quận a", "Quận B", "Quận B"], "dien_tich": [72, 450, 65, 900, 80]})
so_cach = len(b["quan"].value_counts())
lon = b["dien_tich"] > 300
vang_q = {(1, 0): "vang", (2, 0): "vang"}
ve("tn-7-1b1", [bang(["quan"], [['"' + q + '"'] for q in b["quan"]], to_o=vang_q)],
   "đếm xem có mấy cách viết khác nhau (khoảng trắng, chữ hoa đều tính)", [gia(so_cach, "so_cach_viet", to="xanh")],
   ("Ví dụ bảng nhỏ", "Cần ra"))
ve("tn-7-1b2", [bang(["dien_tich"], dong(b, ["dien_tich"]), to_o={(i, 0): "vang" for i in range(5) if lon[i]})],
   "đếm số nhà có diện tích trên 300 m2", [gia(int(lon.sum()), "so_can_la", to="xanh")], ("Ví dụ bảng nhỏ", "Cần ra"))
ve("tn-7-1b", [bang(["quan", "dien_tich"], [['"' + q + '"', int(s)] for q, s in zip(b["quan"], b["dien_tich"])],
                    to_o={**vang_q, **{(i, 1): "vang" for i in range(5) if lon[i]}})],
   "đếm số cách viết quận, và số nhà rộng trên 300 m2",
   [gia(so_cach, "so_cach_viet", to="xanh"), gia(int(lon.sum()), "so_can_la", to="xanh")], ("Ví dụ bảng nhỏ", "Cần ra"))

# 7.1b: bệnh án
b = pd.DataFrame({"mon": ["Trà đào", "trà đào", "Trà sữa", "Trà sữa"], "so_ly": [2, None, 300, 300]})
benh = [["Ô trống", "cột so_ly", int(b["so_ly"].isna().sum())],
        ["Hàng trùng", "giống hệt hàng trên", int(b.duplicated().sum())],
        ["Viết lệch", "Trà đào, trà đào", len(b["mon"].value_counts()) - b["mon"].str.lower().nunique()]]
ve("tn-7-1b-benh-an", [bang(["mon", "so_ly"], dong(b, ["mon", "so_ly"]), to_o={(1, 0): "vang", (1, 1): "vang", (3, 0): "vang", (3, 1): "vang"})],
   "ghi mỗi bệnh, bằng chứng, số hàng", [bang(["Bệnh", "Bằng chứng", "Số hàng"], benh, "bệnh án", to_cot={2: "xanh"})],
   ("Ví dụ bảng khác", "Cần ra"), doc=False)

# 7.2a: đổi chữ thành số rồi cộng
phi = ["2.500 đ", " 4.000 đ", "800 đ "]
so = [2500, 4000, 800]
ve("tn-7-2a", [bang(["phi (chữ)"], [['"' + p + '"'] for p in phi], to_cot={0: "vang"})], "đổi thành số, rồi cộng cả cột",
   [bang(["số"], [[s] for s in so], to_cot={0: "xanh"}), gia(sum(so), "tong_phi", to="xanh")], ("Ví dụ cột khác", "Cần ra"))

# 7.2b: điền trung vị
b = pd.DataFrame({"so_ly": [5.0, None, 1.0]})
giua = statistics.median(b["so_ly"].dropna())
sau = b.fillna({"so_ly": giua})
ve("tn-7-2b", [bang(["so_ly"], dong(b, ["so_ly"]), to_o={(1, 0): "vang"})], "đặt số đứng giữa của 1 và 5 vào ô trống",
   [bang(["so_ly"], dong(sau, ["so_ly"]), to_o={(1, 0): "xanh"}), chu("so_o_trong = " + str(int(sau["so_ly"].isna().sum())))],
   ("Ví dụ cột khác", "Cần ra"))

# 7.2c: đếm tên món sau khi dọn
ten = [" Hồng trà", "HỒNG TRÀ", "Trà vải"]
don = ["hồng trà", "hồng trà", "trà vải"]
ve("tn-7-2c", [bang(["mon"], [['"' + t + '"'] for t in ten], to_cot={0: "vang"})], "dọn tên, rồi đếm có mấy món khác nhau",
   [bang(["mon sau khi dọn"], [['"' + t + '"'] for t in don], to_cot={0: "xanh"}), chu("so_mon = " + str(len(set(don))))],
   ("Ví dụ bảng khác", "Cần ra"))

# 7.3a: hệ số tương quan
b = pd.DataFrame({"cach (km)": [1, 3, 6, 9], "gia": [40, 35, 33, 20]})
ve("tn-7-3a", [bang(list(b), dong(b, list(b)))], "đo mức đi cùng nhau của hai cột, làm tròn 2 chữ số",
   [gia(round(float(b["cach (km)"].corr(b["gia"])), 2), "r_cach", to="xanh")], ("Ví dụ bảng nhỏ", "Cần ra"))

# 7.3b: chỉ giữ một nhóm nhiệt độ rồi đo
b = pd.DataFrame({"nhiet_do": [25, 30, 25, 30, 25, 25], "kem": [20, 44, 24, 48, 28, 32], "duoi_nuoc": [2, 6, 4, 7, 3, 4]})
giu = b["nhiet_do"] == 25
ve("tn-7-3b", [bang(list(b), dong(b, list(b)), to_hang={i: "vang" if giu[i] else "xam" for i in range(6)})],
   "chỉ giữ ngày mát, rồi đo kem và đuối nước",
   [gia(round(float(b[giu]["kem"].corr(b[giu]["duoi_nuoc"])), 2), "r_mat", to="xanh")],
   ("Ví dụ: giữ ngày 25 độ", "Cần ra"))

# 7.3c: trung vị của nhà gần
b = pd.DataFrame({"cach_trung_tam": [2.0, 8.0, 4.5, 12.0, 1.0], "gia": [3000, 2200, 2600, 1900, 3600]})
gan = b["cach_trung_tam"] < 5
ve("tn-7-3c1", [bang(list(b), dong(b, list(b)), to_hang={i: "vang" if gan[i] else "xam" for i in range(5)})],
   "lấy giá đứng giữa của nhà cách dưới 5 km", [gia(so_nguyen(b[gan]["gia"].median()), "gia_gan", to="xanh")],
   ("Ví dụ bảng nhỏ", "Cần ra"))

mau_cau = "Thứ bảy bán 40 ly,\nthứ hai bán 20 ly.\nGiới hạn: mới ghi 2 tuần."
ve("tn-7-3c2", [bang(["ngày", "số ly"], [["thứ hai", 20], ["thứ bảy", 40]], "quán trà sữa")],
   "viết thành câu có số, đơn vị và giới hạn",
   [chu(mau_cau, "phat_hien[0]"), chu("...", "phat_hien[1]"), chu("...", "phat_hien[2]")], ("Ví dụ", "Cần ra: 3 câu"), doc=False)

# "Thử ngay" 7.3c
ve("tn-7-3c", [bang(list(b), dong(b, list(b)), to_hang={i: "vang" if gan[i] else "xam" for i in range(5)})],
   "tính số cho nhóm nhà gần, rồi viết thành câu có giới hạn",
   [gia(so_nguyen(b[gan]["gia"].median()), "giá đứng giữa", to="xanh"),
    chu(f"Nhà cách dưới 5 km: giá giữa\n{so_nguyen(b[gan]['gia'].median())} triệu.\nGiới hạn: chỉ {int(gan.sum())} căn.", "câu của bạn")],
   ("Ví dụ bảng nhỏ", "Cần ra"))

# Báo cáo một trang
im = Image.new("RGB", (1060 * S, 500 * S), "#ffffff")
d = ImageDraw.Draw(im)
viet(d, 20, 28, "Có gì", 22, True, "#1d4ed8")
viet(d, 420, 28, "Cần ra: một trang báo cáo", 22, True, "#15803d")
tb = bang(["quan", "dien_tich", "gia"], [["QUẬN C", 72, "1.900 triệu"], ["Quận B", T, "2.400 triệu"], ["Quận B", 720, "2.100 triệu"]],
          to_o={(0, 0): "vang", (1, 1): "vang", (2, 1): "vang", (0, 2): "vang", (1, 2): "vang", (2, 2): "vang"})
tb.ve(d, 8, 190)
viet(d, 20, 170, "bảng nhà đất thô", 19, True)
mui_ten(d, tb.w + 14, 260, 40)

def dich(x):
    return x + 60


khung(d, dich(340), 52, 640, 432, "#ffffff")
for y, t, p in [(68, "1. Bệnh án", "lỗi nào, bằng chứng, số hàng"), (130, "2. Nhật ký làm sạch", "sửa gì, vì sao, bao nhiêu hàng")]:
    khung(d, dich(360), y, 600, 52, MAU["xanh"])
    viet(d, dich(376), y + 26, t, 21, True)
    viet(d, dich(620), y + 26, p, 18)
viet(d, dich(360), 208, "3. Ít nhất 4 biểu đồ, mỗi cái có chú thích", 21, True)
for i in range(4):
    x = dich(360) + i * 153
    khung(d, x, 228, 141, 112, MAU["lam"])
    for k, h in enumerate([(30, 52, 70), (68, 40, 22), (25, 70, 45), (45, 60, 75)][i]):
        d.rectangle([(x + 22 + k * 36) * S, (322 - h) * S, (x + 48 + k * 36) * S, 322 * S], fill="#2563eb")
viet(d, dich(360), 364, "4. Ba phát hiện, mỗi cái một giới hạn", 21, True)
for i in range(3):
    khung(d, dich(360), 382 + i * 32, 600, 28, MAU["vang"])
    viet(d, dich(376), 396 + i * 32, f"Phát hiện {i + 1}: con số, đơn vị. Giới hạn: ...", 18)
luu(im, "bt-7-bao-cao")

# ---------------- Bài tập 1-5 của Module ----------------

# Bài 1
b1 = pd.DataFrame({"ten": ["Mai", "Nam", "Mai", "Oanh"], "tuoi": [20, None, 20, None], "lop": ["B1", "B2", "B1", None]})
o = {(i, j): "vang" for i in range(4) for j in range(3) if pd.isna(b1.iloc[i, j])}
o.update({(2, j): "hong" for j in range(3)})
kq1 = {"hang": len(b1), "trung": int(b1.duplicated().sum()), "trong": int(b1.isna().sum().sum())}
ve("bt-7-1", [bang(list(b1), dong(b1, list(b1)), "df (hàng hồng: bản sao)", to_o=o)], "đếm số hàng, số hàng trùng, số ô trống",
   [tu_dien(kq1, "dict trả về", to="xanh")])

# Bài 2
luong = [" 8.500.000 đ", "950.000 đ ", "3.200.000 đ"]
kq2 = [8500000, 950000, 3200000]
ve("bt-7-2", [bang(["lương (chữ)"], [['"' + x + '"'] for x in luong], to_cot={0: "vang"})], "đổi cả cột thành số nguyên",
   [bang(["lương (số)"], [[x] for x in kq2], to_cot={0: "xanh"})])

# Bài 3: ngưỡng 250
b3 = pd.DataFrame({"ten": ["Lan", "Minh", "Nga"], "cao": [158.0, 1720.0, 16000.0]})
s3 = b3.copy()
s3.loc[1, "cao"] = b3.loc[1, "cao"] / 10
s3.loc[2, "cao"] = None
ve("bt-7-3", [bang(["ten", "cao (cm)"], dong(b3, ["ten", "cao"]), "bang (nguong = 250)", to_o={(1, 1): "vang", (2, 1): "vang"})],
   "số vượt ngưỡng: chia 10 nếu hết vượt, không thì để trống",
   [bang(["ten", "cao (cm)"], dong(s3, ["ten", "cao"]), "bảng mới", to_o={(1, 1): "xanh", (2, 1): "xanh"})])

# Bài 4
b4 = pd.DataFrame({"mon": [" Trà ổi", "trà ổi", "Cà phê "], "so_ly": [3.0, 3.0, None], "gia": ["15k", "15.000 đ", "22K "]})
s4 = pd.DataFrame({"mon": ["trà ổi", "cà phê"], "so_ly": [3.0, 1.0], "gia": [15 * 1000, 22 * 1000]})
s4["thanh_tien"] = s4["gia"] * s4["so_ly"]
ve("bt-7-4", [bang(["mon", "so_ly", "gia"], [['"' + m + '"', so_nguyen(n), '"' + g + '"'] for m, n, g in b4.values], "bảng thô",
                   to_o={(0, 0): "vang", (2, 0): "vang", (2, 1): "vang", (0, 2): "vang", (1, 2): "vang", (2, 2): "vang"})],
   "dọn, bỏ trùng, trống là 1 ly, tính tiền",
   [bang(list(s4), dong(s4, list(s4)), "bảng mới", to_cot={0: "xanh", 1: "xanh", 2: "xanh", 3: "xanh"})], doc=False)

# Bài 5: bảng nhỏ và biểu đồ cột ngang của r
b5 = pd.DataFrame({"ten": ["An", "Bo", "Chi", "Dư", "Em"], "diem": [4, 5, 6, 8, 9], "gio_choi_game": [9, 9, 5, 4, 2],
                   "gio_ngu": [6, 8, 7, 7, 8], "gio_hoc": [2, 4, 3, 4, 6]})
r = b5.corr(numeric_only=True)["diem"].drop("diem").sort_values()
nhat = r.abs().idxmax()


def ve_cot_r(ten_file, r, nhan):
    fig, ax = plt.subplots(figsize=(5, 3), dpi=150)
    ax.barh(list(r.index), r.values, color=["#16a34a" if n == nhan else "#94a3b8" for n in r.index])
    ax.axvline(0, color="#0f172a", linewidth=1.5)
    for i, v in enumerate(r.values):
        ax.text(v + (0.03 if v >= 0 else -0.03), i, f"{v:.2f}", va="center", ha="left" if v >= 0 else "right", fontsize=13)
    ax.set_xlim(-1.35, 1.35)
    ax.set_title("r của từng cột với diem", fontsize=14)
    ax.tick_params(labelsize=13)
    fig.tight_layout()
    fig.savefig(DAY / ten_file)
    plt.close(fig)


ve_cot_r("bt-7-5-cot.png", r, nhat)
cot5 = ["diem", "gio_choi_game", "gio_ngu", "gio_hoc"]
ve("bt-7-5", [bang(cot5, dong(b5, cot5), "df (dich = diem)", to_cot={0: "vang"})], "tìm thanh dài nhất, trái hay phải",
   [anh("bt-7-5-cot.png", rong=360), chu("trả về '" + nhat + "'")])

# Bài 5, bước nhỏ 3: tìm số lớn nhất
ve("bt-7-5-buoc3", [tu_dien({"a": 0.3, "b": 0.8, "c": 0.5}, "diem_so")], "đi qua từng cặp, nhớ tên của số lớn nhất đang gặp",
   [gia("'b'", "ten_lon_nhat", to="xanh")])

# Hình tổng cho slide "Bài tập 1 đến 4"
im = Image.new("RGB", (1080 * S, 560 * S), "#ffffff")
d = ImageDraw.Draw(im)
o_nho = [
    (10, 10, "Bài 1: khám bảng", bang(["x", "y"], [[1, T], [1, T]], to_o={(0, 1): "vang", (1, 1): "vang"}),
     tu_dien(dict(hang=2, trung=1, trong=2), to="xanh")),
    (545, 10, "Bài 2: chữ thành số", bang(["lương"], [['"900.000 đ"']], to_cot={0: "vang"}), bang(["lương"], [[900000]], to_cot={0: "xanh"})),
    (10, 285, "Bài 3: số quá lớn", bang(["cao"], [[1720], [16000]], to_cot={0: "vang"}), bang(["cao"], [[172], [T]], to_cot={0: "xanh"})),
    (545, 285, "Bài 4: sổ quán", bang(["mon", "gia"], [['" Trà ổi"', '"15k"']], to_cot={0: "vang", 1: "vang"}),
     bang(["mon", "gia"], [["trà ổi", 15000]], to_cot={0: "xanh", 1: "xanh"})),
]
for x, y, t, truoc, sau_ in o_nho:
    khung(d, x, y, 525, 265)
    viet(d, x + 18, y + 30, t, 25, True)
    rong = truoc.w + 70 + sau_.w
    xx = x + (525 - rong) / 2
    truoc.ve(d, xx, y + 150 - truoc.h / 2)
    mui_ten(d, xx + truoc.w + 13, y + 150)
    sau_.ve(d, xx + truoc.w + 70, y + 150 - sau_.h / 2)
luu(im, "bt-7-tong")

# ---------------- Chèn vào notebook ----------------
chen("bai-7-1", "# Đếm số ô trống của CẢ bảng", "tn-7-1a", "Bảng nhỏ có các ô trống tô vàng, cần ra một số là tổng ô trống",
     "Đếm ô trống của **cả bảng** nhà đất `df`.")
chen("bai-7-1", "so_cach_viet", "tn-7-1b1", "Cột tên quận viết nhiều kiểu, cần ra số cách viết", "Đếm số **cách viết** tên quận trong `df`.")
chen("bai-7-1", "so_can_la", "tn-7-1b2", "Cột diện tích có hai số rất lớn tô vàng, cần ra số nhà như vậy", "Đếm số **nhà rộng trên 300 m2** trong `df`.")
chen("bai-7-2", "tong_phi", "tn-7-2a", "Cột chữ có đơn vị đ, cần ra cột số và tổng", "Đổi cột `phi` thành số rồi **cộng tổng**.")
chen("bai-7-2", "so_o_trong", "tn-7-2b", "Cột có một ô trống, cần ra cột đã điền số đứng giữa", "**Điền ô trống** của cột `so_ly` bằng số đứng giữa.")
chen("bai-7-2", "so_mon", "tn-7-2c", "Tên món viết nhiều kiểu, cần ra số món khác nhau", "Dọn tên bằng `don_ten`, rồi **đếm số món khác nhau**.")
chen("bai-7-3", "r_cach", "tn-7-3a", "Bảng khoảng cách và giá, cần ra một số r", "Đo xem **khoảng cách và giá** đi cùng nhau tới đâu.")
chen("bai-7-3", "r_mat", "tn-7-3b", "Chỉ giữ các ngày mát tô vàng, rồi ra một số r", "Làm lại phép đo, **chỉ với ngày mát** (20 độ).")
chen("bai-7-3", "gia_gan", "tn-7-3c1", "Giữ các nhà gần, lấy giá đứng giữa", "Tìm **giá đứng giữa của nhà gần trung tâm**.")
chen("bai-7-3", "phat_hien (một list", "tn-7-3c2", "Từ số liệu viết thành ba câu có số, đơn vị, giới hạn", "Viết **ba phát hiện** thành ba câu.")


def anh_md(ten, mo_ta):
    return f"![{mo_ta}](data:image/png;base64,{base64.b64encode((DAY / f'{ten}.png').read_bytes()).decode()})"


def chen_truoc_md(so, dau, ten, mo_ta):
    """Chèn hình vào cuối ô chữ bắt đầu bằng `dau`."""
    p = NB / f"{so}.ipynb"
    nb = json.loads(p.read_text(encoding="utf-8"))
    for c in nb["cells"]:
        s = "".join(c["source"])
        if c["cell_type"] == "markdown" and s.startswith(dau):
            s = s.split("\n\n![")[0]
            c["source"] = (s + "\n\n" + anh_md(ten, mo_ta)).splitlines(keepends=True)
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


chen_truoc_md("bai-7-1", "### Ghi bệnh án", "tn-7-1b-benh-an", "Ví dụ bệnh án đã điền cho một bảng khác")

# Hình trong sổ bài tập Module 7: ô chữ có metadata hinh
p = NB / "bai-tap-m7.ipynb"
if p.exists():
    nb = json.loads(p.read_text(encoding="utf-8"))
    for c in nb["cells"]:
        ten = c.get("metadata", {}).get("hinh")
        if ten:
            mo_ta = c["metadata"]["mo_ta"]
            c["source"] = anh_md(ten, mo_ta).splitlines(keepends=True)
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("xong Module 7")
