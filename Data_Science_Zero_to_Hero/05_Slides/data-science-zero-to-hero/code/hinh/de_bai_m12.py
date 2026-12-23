"""Vẽ mọi hình của Module 12 (dự án cuối khóa) và chèn vào thư mục 06_Du_An_Cuoi_Khoa.

Chạy: python de_bai_m12.py. Số liệu trong hình là dữ liệu MÔ PHỎNG, tạo ngay trong file này.
"""
import base64
import json
import shutil

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw

from ve_de_bai import DAY, MAU, MUC, NHAT, S, VIEN, _f, anh, bang, chu, ve

DU_AN = DAY.parent.parent.parent.parent / "06_Du_An_Cuoi_Khoa"


def khung(d, x, y, w, h, mau="#f8fafc", vien=VIEN):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], 12 * S, fill=mau, outline=vien, width=int(1.5 * S))


def viet(d, x, y, t, co=20, dam=False, mau=MUC, neo="lm"):
    d.text((x * S, y * S), t, font=_f(co, dam), fill=mau, anchor=neo)


def mui_ten(d, x1, y1, x2, y2):
    d.line([(x1 * S, y1 * S), (x2 * S, y2 * S)], fill="#2563eb", width=4 * S)
    if y1 == y2:
        d.polygon([((x2 + 12) * S, y2 * S), ((x2 - 3) * S, (y2 - 10) * S), ((x2 - 3) * S, (y2 + 10) * S)], fill="#2563eb")
    else:
        d.polygon([(x2 * S, (y2 + 12) * S), ((x2 - 10) * S, (y2 - 3) * S), ((x2 + 10) * S, (y2 - 3) * S)], fill="#2563eb")


def luu(im, ten):
    im.quantize(128).save(DAY / f"{ten}.png", optimize=True)


# ---------------- Con đường 6 bước ----------------
def bang_nho(d, x, y, o):
    """Bảng 3x4 ô nhỏ; o = màu của các ô đặc biệt."""
    for j in range(3):
        d.rectangle([(x + j * 62) * S, y * S, (x + j * 62 + 62) * S, (y + 18) * S], fill="#1e293b")
    for i in range(3):
        for j in range(3):
            d.rectangle([(x + j * 62) * S, (y + 18 + i * 22) * S, (x + j * 62 + 62) * S, (y + 40 + i * 22) * S],
                        fill=MAU[o.get((i, j), "trang")], outline=VIEN, width=S)
            d.line([((x + j * 62 + 16) * S, (y + 29 + i * 22) * S), ((x + j * 62 + 46) * S, (y + 29 + i * 22) * S)], fill="#64748b", width=3 * S)


def duong():
    im = Image.new("RGB", (1080 * S, 560 * S), "#ffffff")
    d = ImageDraw.Draw(im)
    buoc = [("1. Hiểu bài toán", "câu hỏi"), ("2. Hiểu dữ liệu", "bảng thô"), ("3. Chuẩn bị", "bảng sạch"),
            ("4. Phân tích", "biểu đồ"), ("5. Đánh giá", "phát hiện và giới hạn"), ("6. Trình bày", "README và 5 slide")]
    for k, (ten, cam) in enumerate(buoc):
        x, y = 10 + (k % 3) * 367, 12 + (k // 3) * 282
        khung(d, x, y, 326, 250)
        viet(d, x + 163, y + 28, ten, 25, True, "#1d4ed8", "mm")
        khung(d, x + 14, y + 190, 298, 46, MAU["xanh"])
        viet(d, x + 163, y + 213, "Cầm: " + cam, 22, True, MUC, "mm")
        cx, cy = x + 70, y + 74
        if k == 0:
            khung(d, x + 30, cy, 266, 86, MAU["vang"])
            viet(d, x + 163, cy + 28, "Tháng nào quán", 22, True, MUC, "mm")
            viet(d, x + 163, cy + 58, "bán ít nhất?", 22, True, MUC, "mm")
        elif k == 1:
            bang_nho(d, cx, cy, {(0, 1): "vang", (1, 2): "vang", (2, 0): "vang"})
        elif k == 2:
            bang_nho(d, cx, cy, {(0, 1): "xanh", (1, 2): "xanh", (2, 0): "xanh"})
        elif k == 3:
            for i, h in enumerate([62, 84, 30, 70]):
                d.rectangle([(x + 66 + i * 52) * S, (y + 166 - h) * S, (x + 102 + i * 52) * S, (y + 166) * S], fill="#f59e0b" if i == 2 else "#94a3b8")
            d.line([((x + 52) * S, (y + 167) * S), ((x + 282) * S, (y + 167) * S)], fill=MUC, width=2 * S)
        elif k == 4:
            khung(d, x + 30, cy, 266, 46, "#ffffff")
            viet(d, x + 163, cy + 23, "Tháng 3 thấp nhất", 21, True, MUC, "mm")
            khung(d, x + 30, cy + 54, 266, 46, MAU["hong"])
            viet(d, x + 163, cy + 77, "Chỉ có số của 1 năm", 21, False, MUC, "mm")
        else:
            for i in range(2):
                khung(d, x + 34 + i * 140, cy - 4, 118, 104, "#ffffff")
                viet(d, x + 93 + i * 140, cy + 14, ["README", "5 slide"][i], 19, True, MUC, "mm")
                for j in range(4):
                    d.line([((x + 48 + i * 140) * S, (cy + 38 + j * 16) * S), ((x + 138 + i * 140 - (j % 2) * 24) * S, (cy + 38 + j * 16) * S)], fill=VIEN, width=5 * S)
        if k % 3 < 2:
            mui_ten(d, x + 330, y + 125, x + 351, y + 125)
    d.line([(906 * S, 262 * S), (906 * S, 278 * S), (173 * S, 278 * S)], fill="#2563eb", width=4 * S)
    mui_ten(d, 173, 278, 173, 282)
    luu(im, "du-an-duong")


duong()

# ---------------- "Thử ngay" 12.1a, 12.1b ----------------
ve("tn-12-1a",
   [bang(["Điều tôi quan tâm"], [["quán trà sữa của nhà"]], to_cot={0: "vang"})],
   "viết 3 câu hỏi, giữ 1 câu, ghi về dữ liệu",
   [bang(["Câu hỏi", "Qua thử?"], [["Làm sao để giàu?", "không"], ["Bán thế nào?", "không"], ["Tháng nào bán ít nhất?", "có"]],
         to_hang={0: "xam", 1: "xam", 2: "xanh"}),
    bang(["Mục", "Ghi"], [["Bộ dữ liệu", "sổ bán hàng"], ["Giấy phép", "của nhà mình"], ["3 cột", "ngày, món, tiền"]], to_cot={1: "xanh"})])

buoc = ["1. Bài toán", "2. Dữ liệu", "3. Chuẩn bị", "4. Phân tích", "5. Đánh giá", "6. Trình bày"]
sp = ["câu hỏi", "ghi chú cột", "hàm làm sạch", "2 biểu đồ", "trả lời, giới hạn", "README, 5 slide"]
ngay = ["thứ 2", "thứ 3", "thứ 5", "thứ 7", "chủ nhật", "thứ 2 sau"]
ve("tn-12-1b", [bang(["Bước", "Sản phẩm", "Ngày"], [[b, "____", "____"] for b in buoc], "mẫu còn trống", to_cot={1: "vang", 2: "vang"})],
   "điền mỗi bước một sản phẩm và một ngày",
   [bang(["Bước", "Sản phẩm", "Ngày"], [list(h) for h in zip(buoc, sp, ngay)], "kế hoạch của bạn", to_cot={1: "xanh", 2: "xanh"})],
   ("Có gì", "Cần ra (ví dụ)"))

# ---------------- Mỗi mục của mau_du_an.ipynb trông thế nào khi xong ----------------
rng = np.random.default_rng(12)
tho = pd.DataFrame({"ma_don": np.arange(1, 41), "thang": np.repeat([1, 2, 3, 4], 10), "tien": rng.integers(20, 61, 40).astype(float)})
tho.loc[tho["thang"] == 3, "tien"] = rng.integers(15, 36, 10)
tho.loc[[4, 17], "tien"] = np.nan
tho = pd.concat([tho, tho.iloc[[7]]], ignore_index=True)
sach = tho.drop_duplicates().copy()
sach["tien"] = sach["tien"].fillna(sach["tien"].median())
tong = sach.groupby("thang")["tien"].sum()
it = int(tong.idxmin())
NGUON = "dữ liệu mô phỏng"


def muc(ten, khoi):
    """Hình nhỏ: một mục đã làm xong."""
    w = max(sum(k.w for k in khoi) + 30 * (len(khoi) - 1) + 48, 620)
    h = max(k.h for k in khoi) + 78
    im = Image.new("RGB", (int(w * S), int(h * S)), "#ffffff")
    d = ImageDraw.Draw(im)
    khung(d, 4, 4, w - 8, h - 8, "#ffffff")
    viet(d, 22, 30, "Ví dụ mục này khi làm xong", 20, True, "#15803d")
    viet(d, w - 22, 30, NGUON, 17, False, NHAT, "rm")
    x = 24
    for k in khoi:
        k.ve(d, x, 58)
        x += k.w + 30
    luu(im, ten)


muc("du-an-muc-1", [chu("Câu hỏi: tháng nào quán bán ít tiền nhất?\nAi cần: chủ quán, để chuẩn bị khuyến mãi.\nSẽ trả lời bằng: biểu đồ cột theo tháng.")])
muc("du-an-muc-2", [bang(["ma_don", "thang", "tien"], [[5, 1, None], [8, 1, int(tho["tien"][7])], [8, 1, int(tho["tien"][7])]], "vài hàng đáng chú ý", to_o={(0, 2): "vang"}, to_hang={2: "hong"}),
                    chu(f"{len(tho)} hàng, {tho.shape[1]} cột\ntien: nghìn đồng\nô trống: {int(tho['tien'].isna().sum())}\nhàng trùng: {int(tho.duplicated().sum())}")])
muc("du-an-muc-3", [bang(["Sửa gì", "Vì sao", "Số hàng"], [["bỏ hàng trùng", "nhập hai lần", int(tho.duplicated().sum())],
                                                          ["điền trung vị", "giữ lại hàng", int(tho.drop_duplicates()["tien"].isna().sum())]],
                         "nhật ký làm sạch", to_cot={2: "xanh"}),
                    chu(f"sau khi sửa:\n{len(sach)} hàng\n0 ô trống")])
fig, ax = plt.subplots(figsize=(5, 2.8), dpi=150)
ax.bar([f"T{t}" for t in tong.index], tong.values, color=["#f59e0b" if t == it else "#94a3b8" for t in tong.index])
ax.set_title(f"Tháng {it} bán ít tiền nhất")
ax.set_ylabel("Tổng tiền (nghìn đồng)")
fig.tight_layout()
fig.savefig(DAY / "du-an-muc-4-bieu-do.png")
plt.close(fig)
muc("du-an-muc-4", [anh("du-an-muc-4-bieu-do.png", rong=440)])
muc("du-an-muc-5", [chu(f"Trả lời: tháng {it} thấp nhất, {int(tong[it])} nghìn đồng.\nChắc đến đâu: đúng với sổ của 4 tháng này.\nGiới hạn: chưa có năm trước để so;\nchưa biết vì sao tháng đó thấp.")])
muc("du-an-muc-6", [chu(f"Phát hiện 1: tháng {it} bán ít nhất\n+ 1 biểu đồ cột\nPhát hiện 2: ... + 1 biểu đồ"),
                    chu("[x] README đã điền\n[x] 5 slide\n[x] đã soát tự chấm")])

# ---------------- Chèn vào thư mục dự án ----------------
shutil.copyfile(DAY / "du-an-duong.png", DU_AN / "duong_6_buoc.png")

# Bản cho slide: khổ 16:9, có tiêu đề, chừa lề dưới để thanh điều khiển không che
nen = Image.new("RGB", (2400, 1350), "#ffffff")
hinh = Image.open(DAY / "du-an-duong.png").convert("RGB").resize((1950, 1011), Image.LANCZOS)
nen.paste(hinh, (225, 135))
ImageDraw.Draw(nen).text((1200, 72), "Con đường 6 bước của dự án", font=_f(34, True), fill=MUC, anchor="mm")
luu(nen, "du-an-duong-slide")


def anh_md(ten, mo_ta):
    return f"![{mo_ta}](data:image/png;base64,{base64.b64encode((DAY / f'{ten}.png').read_bytes()).decode()})"


p = DU_AN / "mau_du_an.ipynb"
nb = json.loads(p.read_text(encoding="utf-8"))
cs = [c for c in nb["cells"] if not c.get("metadata", {}).get("hinh")]


def o_hinh(ten, mo_ta, loi):
    o = {"cell_type": "markdown", "metadata": {"hinh": ten}, "source": (loi + "\n\n" + anh_md(ten, mo_ta)).splitlines(keepends=True)}
    if any("id" in c for c in cs):
        o["id"] = ten
    return o


MO_TA = ["câu hỏi, người cần và cách trả lời", "ba hàng đầu và ghi chú về bảng", "nhật ký làm sạch và bảng sau khi sửa",
         "biểu đồ cột có tiêu đề là câu trả lời", "câu trả lời, độ chắc chắn và giới hạn", "hai phát hiện và danh sách việc đã xong"]
ra = []
for c in cs:
    ra.append(c)
    s = "".join(c["source"])
    if c["cell_type"] == "markdown" and s.startswith("# Dự án"):
        ra.append(o_hinh("du-an-duong", "Sáu bước của dự án và thứ bạn cầm sau mỗi bước", "Con đường của cả dự án:"))
    for i in range(6):
        if c["cell_type"] == "markdown" and s.startswith(f"## Bước {i + 1}:"):
            ra.append(o_hinh(f"du-an-muc-{i + 1}", "Ví dụ: " + MO_TA[i], "Số trong hình chỉ để minh họa. Bạn viết theo dự án của mình."))
nb["cells"] = ra
p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("xong Module 12")
