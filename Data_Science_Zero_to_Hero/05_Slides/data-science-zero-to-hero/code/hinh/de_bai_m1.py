"""Hình đề bài Module 1: "Thử ngay", việc tự làm ở Bước 3, 5 bài tập và các hình ý chính.

Chạy lại: PYTHONUTF8=1 python de_bai_m1.py
(vẽ hình, chèn vào bai-1-1 ... bai-1-6 và làm mới hình trong bai-tap-m1.ipynb)

Kết quả trong hình do máy tính ra. Riêng 5 bài tập: dùng công cụ khác với bài học, để file này không thành lời giải.
"""
import base64
import json
from bisect import bisect_right
from collections import Counter
from itertools import compress
from statistics import fmean

from de_bai_m0 import CAU, VI_DU, chay, ly, nhan_dan
from ve_de_bai import (DAY, MAU, MUC, NB, NHAT, VIEN, S, _f, _Khoi, _o, _rong, bang, chen, chu, day, gia, tu_dien,
                       ve)


def xu(n, ten="", nhom=0, du_mau="#fde68a", chu_nhom="người"):
    """n đồng xu. nhom > 0: chia đều thành nhom phần, phần lẻ để riêng."""
    moi, le = (n // nhom, n % nhom) if nhom else (n, 0)

    def tron(d, x, y, mau):
        d.ellipse([x * S, y * S, (x + 24) * S, (y + 24) * S], fill=mau, outline=MUC, width=S)

    if not nhom:
        cot = min(n, 10)
        return _Khoi(cot * 28, ((n - 1) // 10 + 1) * 28,
                     lambda d, x, y: [tron(d, x + (i % 10) * 28, y + (i // 10) * 28, du_mau) for i in range(n)], ten)
    cot = min(moi, 3)
    w1, h1 = cot * 28 + 14, ((moi - 1) // 3 + 1) * 28 + 14

    def v(d, x, y):
        for k in range(nhom):
            a = x + k * (w1 + 10)
            d.rounded_rectangle([a * S, y * S, (a + w1) * S, (y + h1) * S], 9 * S, fill=MAU["xanh"], outline="#15803d", width=2 * S)
            for i in range(moi):
                tron(d, a + 8 + (i % 3) * 28, y + 8 + (i // 3) * 28, du_mau)
            d.text(((a + w1 / 2) * S, (y + h1 + 13) * S), f"{chu_nhom} {k + 1}", font=_f(15), fill=MUC, anchor="mm")
        a = x + nhom * (w1 + 10) + 8
        for i in range(le):
            tron(d, a, y + 8 + i * 28, "#fca5a5")
        d.text(((a + 12) * S, (y + h1 + 13) * S), f"dư {le}", font=_f(15, True), fill="#b91c1c", anchor="mm")
    return _Khoi(nhom * (w1 + 10) + 52, h1 + 26, v, ten)


def thanh(tong, phan_bot, ten="", chu_con="còn phải trả", chu_bot="được bớt"):
    """Một thanh tiền, phần bên phải bị cắt đi."""
    w = 360

    def v(d, x, y):
        cat = w * (1 - phan_bot)
        _o(d, x, y, cat - 2, 48, chu_con, MAU["xanh"], True, co=18)
        _o(d, x + cat + 2, y, w - cat - 2, 48, chu_bot, MAU["xam"], co=16)
        d.text(((x + w / 2) * S, (y + 64) * S), f"cả thanh: {tong}", font=_f(17), fill=NHAT, anchor="mm")
    return _Khoi(w, 74, v, ten)


def truc(lo, hi, vung, moc, diem=(), ten="", w=520):
    """Trục số. vung = [(từ, đến, nhãn, màu)], moc = các ngưỡng, diem = [(vị trí, nhãn)] chấm đỏ phía trên."""
    def px(x, v):
        return x + 10 + (v - lo) / (hi - lo) * w

    def v(d, x, y):
        for a, b, nhan, mau in vung:
            d.rectangle([px(x, a) * S, (y + 40) * S, px(x, b) * S, (y + 74) * S], fill=MAU[mau], outline=VIEN, width=S)
            d.text(((px(x, a) + px(x, b)) / 2 * S, (y + 57) * S), nhan, font=_f(17, True), fill=MUC, anchor="mm")
        for m in moc:
            d.line([(px(x, m) * S, (y + 34) * S), (px(x, m) * S, (y + 80) * S)], fill=MUC, width=3 * S)
            d.text((px(x, m) * S, (y + 95) * S), str(m), font=_f(19, True), fill=MUC, anchor="mm")
        for so, nhan in diem:
            a = px(x, so)
            d.ellipse([(a - 8) * S, (y + 25) * S, (a + 8) * S, (y + 41) * S], fill="#dc2626")
            d.text((a * S, (y + 11) * S), nhan, font=_f(16, True), fill="#b91c1c", anchor="mm")
    return _Khoi(w + 20, 108, v, ten)


def o_chu(s, ten=""):
    """Chuỗi tách thành từng ô ký tự; dấu cách là ô vàng trống."""
    return day(list(s), ten, to={i: "vang" for i, c in enumerate(s) if c == " "})


def ham(ten_ham, cac_lan, ten=""):
    """Bảng 'gọi thế này -> trả về thế này', kết quả do hàm thật tính."""
    return bang(["Gọi", "Cần trả về"], [[f"{ten_ham}({', '.join(map(repr, a))})", kq] for a, kq in cac_lan], ten,
                to_cot={1: "xanh"})


def hinh_bai_1_1():
    ve("tn-1-1a", [ly(3, "3 ly, một ly 20000", "20000")], "đặt tên cho giá và số ly, rồi tính tiền cả đơn",
       [nhan_dan("gia_tra_dao", 20000, "trang"), nhan_dan("so_ly_dao", 3, "trang"), nhan_dan("tong_tien", 20000 * 3, "xanh")],
       nhan=VI_DU)
    ve("tn-1-1b", [xu(20, "20 đồng, 3 người góp")], "chia đều, không xé lẻ đồng nào",
       [xu(20, "", nhom=3), nhan_dan("moi_nguoi", 20 // 3, "xanh"), nhan_dan("con_du", 20 % 3, "vang")], nhan=VI_DU)
    ve("tn-1-1b-2", [gia(20000, "giá gốc", to="trang"), gia("giảm 25 phần trăm")], "bớt phần được giảm",
       [thanh(20000, 0.25), nhan_dan("phai_tra", int(20000 * (1 - 0.25)), "xanh")], nhan=VI_DU)


def hinh_bai_1_2():
    noi = "Cà" + " " + "phê"
    ve("tn-1-2a", [gia("Cà", to="trang"), gia("phê", to="trang")], "ghép hai chữ, chừa một chỗ trống ở giữa, rồi đếm",
       [o_chu(noi, "cau_noi (ô vàng là dấu cách)"), nhan_dan("do_dai", len(noi), "xanh")], nhan=VI_DU)
    ly_so = 3
    ve("tn-1-2b", [chu('nhan = "Ly số " + so_ly', "dòng code báo đỏ"), nhan_dan("so_ly", ly_so, "vang")],
       "sửa để chữ và số ghép được với nhau",
       [o_chu("Ly số " + str(ly_so), "nhan")], nhan=VI_DU)
    ve("tn-1-2b-2", [gia("100 chia 7", to="trang"), chu(chay("print(100 / 7)"), "máy tính ra")],
       "giữ một chữ số sau dấu chấm, cất thành chữ",
       [nhan_dan("chu_tb", f'"{100 / 7:.1f}"', "xanh")], nhan=VI_DU)
    nguoi = [("An", 20, True), ("Bi", 20, False), ("Cu", 12, True)]
    ve("tn-1-2c", [bang(["Người", "tuoi", "co_ve"], [list(r) for r in nguoi])],
       "vào được khi đủ 16 tuổi và có vé",
       [bang(["Người", "duoc_vao"], [[t, n >= 16 and v] for t, n, v in nguoi],
             to_o={(i, 1): "xanh" if n >= 16 and v else "xam" for i, (t, n, v) in enumerate(nguoi)})], nhan=VI_DU)
    don = [("A", 150000, 1), ("B", 40000, 6), ("C", 40000, 2)]
    ve("tn-1-2c-2", [bang(["Đơn", "tong", "so_ly"], [list(r) for r in don])],
       "giảm khi tiền từ 100000, hoặc mua từ 5 ly",
       [bang(["Đơn", "duoc_giam"], [[m, t >= 100000 or s >= 5] for m, t, s in don],
             to_o={(i, 1): "xanh" if t >= 100000 or s >= 5 else "xam" for i, (m, t, s) in enumerate(don)})], nhan=VI_DU)


def hinh_bai_1_3():
    mau = ["hồng", "nâu", "trắng"]
    moi = mau[:]
    moi[1] = "đen"
    ve("tn-1-3a", [day(mau, "mau", to={1: "vang"}, chi_so=True)], 'đổi ô ở giữa thành màu khác ("đen")',
       [day(moi, "mau", to={1: "xanh"}, chi_so=True)], nhan=VI_DU)
    nd = [20, 26, 22]
    ve("tn-1-3b", [day(nd, "nhiet_do", to={nd.index(min(nd)): "lam", nd.index(max(nd)): "hong"})],
       "lấy số lớn nhất bớt đi số nhỏ nhất", [nhan_dan("chenh_lech", max(nd) - min(nd), "xanh")], nhan=VI_DU)
    ten = ["An", "Bo", "Chi", "Dũng"]
    ve("tn-1-3b-2", [day(ten, "xep_hang", to={2: "vang", 3: "vang"}, chi_so=True)], "lấy riêng hai ô cuối",
       [day(ten[-2:], "hai_nguoi_cuoi", to="xanh")], nhan=VI_DU)
    don = [{"khach": "Hoa", "tien": 30}, {"khach": "Nam", "tien": 55}, {"khach": "Vy", "tien": 20}]
    ve("tn-1-3c", [bang(["khach", "tien"], [list(r.values()) for r in don], "don_hang", to_o={(1, 1): "vang"},
                        chi_so=["đơn 0", "đơn 1", "đơn 2"])],
       "lấy số tiền của đơn thứ hai", [nhan_dan("tien_cua_don", don[1]["tien"], "xanh")], nhan=VI_DU)


def hinh_bai_1_4():
    thu = [2, 8, 5]
    ve("tn-1-4a", [truc(0, 10, [(0, 5, "giảm 0", "xam"), (5, 10, "giảm 10", "xanh")], [5],
                        [(2, "2 ly"), (8, "8 ly"), (5, "5 ly ?")], "số ly mua (mốc 5)", w=320)],
       "máy tự chọn mức giảm theo số ly",
       [bang(["so_ly", "giam"], [[n, "?" if n == 5 else (0, 10)[n >= 5]] for n in thu], to_cot={1: "xanh"},
             to_o={(2, 1): "vang"})])
    ds = []
    buoc = []
    for i in range(5, 8):
        ds.append(i)
        buoc.append(day(list(ds), f"sau vòng {len(ds)}", to={len(ds) - 1: "xanh"}))
    ve("tn-1-4b", [gia("[ ]", "kq (đang rỗng)", to="trang"), day(list(range(5, 8)), "các số 5, 6, 7", to="lam")],
       "bỏ lần lượt từng số vào list", buoc, nhan=VI_DU)
    nd = [20, 39, 37, 22]
    ve("tn-1-4c", [day(nd, "nhiet_do", to={i: "vang" if t > 34 else "xam" for i, t in enumerate(nd)})],
       "đếm số ngày nóng hơn 34 độ", [nhan_dan("so_ngay_nong", sum(t > 34 for t in nd), "xanh")], nhan=VI_DU)
    tens = ["Vy", "Hằng", "Na", "Khánh"]
    ve("tn-1-4c-2", [day(tens, "ten", to={i: "vang" if len(t) > 3 else "xam" for i, t in enumerate(tens)})],
       "giữ tên dài hơn 3 ký tự, theo đúng thứ tự",
       [day(list(compress(tens, [len(t) > 3 for t in tens])), "ten_dai", to="xanh")], nhan=VI_DU)


def hinh_bai_1_5():
    gio = ["bơ"]
    sau = gio + ["xoài"]
    ve("tn-1-5a", [day(gio, "gio", to="trang"), gia("xoài", "mon")], "công thức: cho món vào cuối giỏ",
       [day(sau, "gio sau khi gọi", to={1: "xanh"})], nhan=VI_DU)
    ve("tn-1-5b", [chu("tien_ship(km, gia_moi_km=5)", "hàm cần viết")],
       "đưa về số tiền: số km nhân giá một km",
       [ham("tien_ship", [((4,), 4 * 5), ((4, 3), 4 * 3)])])
    chi = [("Hoa", 10), ("Nam", 5), ("Hoa", 7)]
    tong = {}
    for k in dict(chi):
        tong[k] = sum(t for a, t in chi if a == k)
    ve("tn-1-5c", [bang(["ai", "tien"], [list(r) for r in chi], "chi", to_hang={0: "lam", 1: "hong", 2: "lam"})],
       "gộp tiền của cùng một người", [tu_dien(tong, "tong_chi", to="xanh")], nhan=VI_DU)


def hinh_bai_1_6():
    d = [4, 8, 5]
    ve("tn-1-6a", [day(d, "diem", to={0: "xam", 2: "vang"}, chi_so=True), gia(d[0], "cuoi đang lấy nhầm", to="xam")],
       "lấy điểm đứng cuối dãy", [nhan_dan("cuoi", d[-1], "xanh")], nhan=VI_DU)
    g = {}
    exec("def tong_tien(ds_gia):\n    tong = 0\n    for gia in ds_gia:\n        tong = tong + gia\n        return tong\n", g)
    ve("tn-1-6b", [day([4, 6], "ds_gia", to="trang"), gia(g["tong_tien"]([4, 6]), "hàm hỏng đang trả về", to="xam")],
       "sửa hàm để cộng đủ mọi giá", [gia(sum([4, 6]), "cần trả về", to="xanh")], nhan=VI_DU)
    ve("tn-1-6c", [chu("tien_thua(khach_dua, gia)", "hàm cần viết"), gia("đưa 100, giá 60", to="trang")],
       "tính tiền phải thối lại cho khách",
       [ham("tien_thua", [((100, 60), 100 - 60), ((30, 30), 30 - 30)])], nhan=VI_DU)


def hinh_bai_tap():
    ds, nguong = [8, 3, 5, 6], 5
    dat = [x >= nguong for x in ds]
    ve("bt-1-1", [day(ds, "ds_diem", to={i: "xanh" if d else "xam" for i, d in enumerate(dat)}), gia(nguong, "nguong")],
       "đếm xem có mấy điểm từ ngưỡng trở lên",
       [gia(sum(dat), "trả về", to="xanh")])
    so = [6, 8, 10]
    ve("bt-1-2", [day(so, "ds_so", to="trang"), gia("[ ]", "một list rỗng", to="trang")],
       "tìm số trung bình của dãy",
       [bang(["Dãy", "Trả về"], [[str(so), fmean(so).__repr__()], ["[]", repr(float(0))]], to_cot={1: "xanh"})])
    muc = ["Lạnh", "Mát", "Nóng"]
    thu = [8, 20, 31]
    ve("bt-1-3", [truc(0, 40, [(0, 15, "Lạnh", "lam"), (15, 25, "Mát", "xanh"), (25, 40, "Nóng", "hong")], [15, 25],
                       [(t, f"{t} độ") for t in thu], "đúng 15 là Mát, đúng 25 là Nóng", w=330)],
       "gọi tên thời tiết theo nhiệt độ",
       [bang(["t", "Trả về"], [[t, muc[bisect_right([15, 25], t)]] for t in thu], to_cot={1: "xanh"})])
    tu = ["cam", "ổi", "cam", "cam"]
    mau = {"cam": "vang", "ổi": "hong"}
    dem = dict(Counter(tu))
    ve("bt-1-4", [day(tu, "ds_tu", to={i: mau[t] for i, t in enumerate(tu)})], "đếm mỗi từ xuất hiện mấy lần",
       [tu_dien(dem, "trả về một dict", to=mau)])
    sp = [("Kẹo", 3), ("Cặp", 90), ("Tẩy", 8)]
    toi_da = 8
    ok = [g <= toi_da for _, g in sp]
    ve("bt-1-5", [bang(["ten", "gia"], [list(r) for r in sp], f"gia_toi_da = {toi_da}",
                       to_hang={i: "xanh" if k else "xam" for i, k in enumerate(ok)})],
       "giữ tên món không đắt hơn mức tối đa",
       [day([t for t, _ in compress(sp, ok)], "trả về", to="xanh")])


def hinh_y_chinh():
    ve("y-1-1b", [xu(7, "7 viên kẹo, 2 bạn")], "chia đều, không bẻ viên nào",
       [xu(7, "", nhom=2, chu_nhom="bạn"),
        bang(["Phép tính", "Nghĩa", "Ra"], [["7 // 2", "mỗi bạn được", 7 // 2], ["7 % 2", "còn lẻ", 7 % 2],
                                            ["7 / 2", "nếu bẻ được", 7 / 2]], to_cot={2: "xanh"})],
       nhan=("Có gì", "Chia ra"), doc=True)
    so_ly, ten_mon = 2, "Trà đào"
    ve("y-1-2b", [chu('f"{so_ly} ly {ten_mon}"', "khuôn có chỗ trống"),
                  nhan_dan("so_ly", so_ly), nhan_dan("ten_mon", f'"{ten_mon}"', "hong")],
       "mỗi ngoặc nhọn được thay bằng giá trị",
       [chu(f"{so_ly} ly {ten_mon}", "câu chữ làm ra")], nhan=("Có gì", "Được gì"), doc=True)
    ve("y-1-2c", [truc(0, 6, [(0, 3, "False", "xam"), (3, 6, "True", "xanh")], [3], [(2, "2 ly"), (3, "3 ly"), (5, "5 ly")],
                       "số ly, mốc là 3", w=300)],
       "hỏi từng đơn: so_ly >= 3 ?",
       [bang(["so_ly", "so_ly >= 3"], [[n, n >= 3] for n in (2, 3, 5)],
             to_o={(i, 1): "xanh" if n >= 3 else "xam" for i, n in enumerate((2, 3, 5))})], nhan=("Có gì", "Trả lời"), doc=True)


HINH_NB = [
    ("bai-1-1", "# Một ly trà đào", "tn-1-1a", "Ba ly trà đào: đặt tên giá, số ly rồi tính tổng tiền"),
    ("bai-1-1", "# 100000 đồng chia", "tn-1-1b", "20 đồng chia đều cho 3 người, còn dư vài đồng"),
    ("bai-1-1", "# Ly giá 40000", "tn-1-1b-2", "Thanh tiền bị cắt phần được giảm, còn lại phần phải trả"),
    ("bai-1-2", '# Nối "Trà" và "sữa"', "tn-1-2a", "Hai chữ ghép lại có một dấu cách, rồi đếm số ký tự"),
    ("bai-1-2", "# Dòng dưới bị TypeError", "tn-1-2b", "Dòng ghép chữ với số bị lỗi được sửa thành một câu chữ"),
    ("bai-1-2", "# 50000 đồng chia cho 3", "tn-1-2b-2", "Kết quả phép chia được giữ một chữ số sau dấu chấm"),
    ("bai-1-2", "# tuoi = 15", "tn-1-2c", "Bảng ba người: chỉ người đủ tuổi và có vé được vào"),
    ("bai-1-2", "# Quán giảm giá khi", "tn-1-2c-2", "Bảng ba đơn: đơn đạt một trong hai điều kiện thì được giảm"),
    ("bai-1-3", "# Đổi ô ở giữa", "tn-1-3a", "List ba màu, ô ở giữa được đổi màu khác"),
    ("bai-1-3", "# Tạo biến chenh_lech", "tn-1-3b", "Dãy nhiệt độ: số lớn nhất bớt số nhỏ nhất"),
    ("bai-1-3", "# Tạo biến cuoi_tuan", "tn-1-3b-2", "Từ bốn tên, lấy riêng hai tên cuối"),
    ("bai-1-3", "# Tạo biến tien_minh", "tn-1-3c", "Bảng ba đơn hàng, lấy số tiền của đơn thứ hai"),
    ("bai-1-4", "# Mua từ 5 ly", "tn-1-4a", "Trục số ly: dưới 5 giảm 0, từ 5 giảm 10"),
    ("bai-1-4", "# Dùng for và range", "tn-1-4b", "List rỗng được bỏ vào lần lượt từng số"),
    ("bai-1-4", "# Tạo biến so_ngay_nong", "tn-1-4c", "Dãy nhiệt độ, tô vàng ngày nóng hơn 34 và đếm"),
    ("bai-1-4", "# Tạo list ten_dai", "tn-1-4c-2", "Giữ các tên dài hơn 3 ký tự vào list mới"),
    ("bai-1-5", "# Viết hàm them_mon", "tn-1-5a", "Hàm thêm một món vào cuối giỏ"),
    ("bai-1-5", "# Viết hàm tien_ship", "tn-1-5b", "Bảng gọi hàm tien_ship và số tiền trả về"),
    ("bai-1-5", "# Tạo dict tong_chi", "tn-1-5c", "Bảng chi tiêu được gộp theo người thành một dict"),
    ("bai-1-6", "# Ô này chạy được nhưng", "tn-1-6a", "Dãy điểm: cần lấy điểm đứng cuối"),
    ("bai-1-6", "# Hàm này CỐ Ý viết sai", "tn-1-6b", "Hàm hỏng trả về thiếu, cần cộng đủ mọi giá"),
    ("bai-1-6", "def tien_thua", "tn-1-6c", "Bảng gọi hàm tien_thua và tiền thối lại"),
]


def lam_moi_bai_tap():
    """Thay ảnh trong các ô có metadata hinh của bai-tap-m1.ipynb."""
    p = NB / "bai-tap-m1.ipynb"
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
    for f in (hinh_bai_1_1, hinh_bai_1_2, hinh_bai_1_3, hinh_bai_1_4, hinh_bai_1_5, hinh_bai_1_6, hinh_bai_tap, hinh_y_chinh):
        f()
    for nb, o, h, mo_ta in HINH_NB:
        chen(nb, o, h, mo_ta, CAU)
    lam_moi_bai_tap()
