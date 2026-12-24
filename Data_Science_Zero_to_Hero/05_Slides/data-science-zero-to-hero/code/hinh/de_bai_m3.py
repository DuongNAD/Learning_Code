"""Hình đề bài Module 3 (pandas): "Thử ngay", việc tự làm ở Bước 3, 5 bài tập và hình ý chính.

Chạy lại: PYTHONUTF8=1 python de_bai_m3.py
(vẽ hình, chèn vào bai-3-1 ... bai-3-3 và làm mới hình trong bai-tap-m3.ipynb)

Kết quả trong hình do máy tính ra bằng Python thuần (list, dict), không dùng pandas, để file này không thành lời giải.
"""
from collections import Counter

from PIL import Image

from de_bai_m2 import chuoi, cot_viec, lam_moi, tron
from ve_de_bai import DAY, bang, chen, chu, day, gia, tu_dien, ve


def cong(hang, khoa, so):
    """Cộng dồn theo nhóm bằng dict."""
    ra = {}
    for h in hang:
        ra[h[khoa]] = ra.get(h[khoa], 0) + h[so]
    return ra


def lon_truoc(d):
    return sorted(d.items(), key=lambda kv: kv[1], reverse=True)


def thu_ngay():
    # Bài 3.1, Phần a
    don = [["E1", "Bút chì", 4], ["E2", "Thước", 2], ["E3", "Tẩy", 6], ["E4", "Kéo", 1]]
    cot = ["ma_don", "san_pham", "so_luong"]
    ve("tn-3-1a", [bang(cot, don, "don", to_hang={0: "xanh", 1: "xanh"})], "lấy các hàng đầu tiên (hình: 2 hàng)",
       [bang(cot, don[:2], "vài hàng đầu", to_hang={0: "xanh", 1: "xanh"})])
    # Phần b
    don = [["E1", "Áo", 120], ["E2", "Giày", 400], ["E3", "Balo", 300], ["E4", "Mũ", 90]]
    ve("tn-3-1b", [bang(["ma_don", "san_pham", "don_gia"], don, "don",
                        to_hang={i: "xanh" if h[2] >= 300 else "xam" for i, h in enumerate(don)}, to_cot={1: "xam"})],
       "giữ đơn giá từ 300 trở lên, chỉ lấy 2 cột mã đơn và đơn giá",
       [bang(["ma_don", "don_gia"], [[h[0], h[2]] for h in don if h[2] >= 300], "dat_tien", to_cot={0: "xanh", 1: "xanh"})])
    # Phần c
    don = [["E1", 2, 15], ["E2", None, 30], ["E3", 1, 20], ["E4", 3, None]]
    du = [h for h in don if None not in h]
    cot = ["ma_don", "so_luong", "don_gia"]
    ve("tn-3-1c", [bang(cot, don, "don", to_hang={i: "xam" for i, h in enumerate(don) if None in h})],
       "bỏ hàng có ô trống và đếm số hàng đã mất",
       [bang(cot, du, "don_du", to_hang={0: "xanh", 1: "xanh"}), gia(len(don) - len(du), "so_mat", to="xanh")])
    # Bài 3.2, Phần a
    don = [["Đồ uống", 20], ["Bánh", 50], ["Đồ uống", 30], ["Bánh", 70]]
    nhom = {}
    for ten, g in don:
        nhom.setdefault(ten, []).append(g)
    tb = {k: tron(sum(v) / len(v)) for k, v in nhom.items()}
    mau = {"Đồ uống": "lam", "Bánh": "hong"}
    ve("tn-3-2a", [bang(["danh_muc", "don_gia"], don, "don", to_hang={i: mau[h[0]] for i, h in enumerate(don)})],
       "tính đơn giá trung bình mỗi danh mục, lớn đứng trước",
       [bang(["danh_muc", "trung bình"], lon_truoc(tb), "gia_tb", to_hang={i: mau[k] for i, (k, _) in enumerate(lon_truoc(tb))})])
    # Phần b
    khach = [["M1", "Lan"], ["M2", "Minh"], ["M3", "Nga"]]
    don = [["E1", "M1"], ["E2", "M2"]]
    co = {d[1] for d in don}
    chuoi("tn-3-2b", [("khach", [bang(["ma_kh", "ten"], khach, to_hang={i: "xanh" for i, k in enumerate(khach) if k[0] not in co})]),
                      ("don", [bang(["ma_don", "ma_kh"], don)]),
                      ("chua_mua: khách chưa có đơn", [bang(["ma_kh", "ten", "ma_don"], [k + [None] for k in khach if k[0] not in co])])], cung_vao=(0,))
    # Phần c
    v = [[20, 2], [35, 3]]
    chuoi("tn-3-2c", [("ve (giữ nguyên)", [bang(["gia", "phi"], v)]),
                      ("ve_moi: bản chép thêm cột", [bang(["gia", "phi", "tong"], [h + [h[0] + h[1]] for h in v], to_cot={2: "xanh"})])])
    # Bài 3.3, Phần a
    ds = ["Trà", "Bánh", "Trà", "Kem", "Trà", "Bánh"]
    ve("tn-3-3a", [bang(["san_pham"], [[x] for x in ds], "mỗi hàng là một đơn")], "đếm mỗi sản phẩm có mấy đơn",
       [bang(["san_pham", "số đơn"], Counter(ds).most_common(), "dem_sp", to_cot={1: "xanh"})])
    # Phần b
    ngay = ["2025-01-20", "2025-02-03", "2025-02-27", "2025-03-01"]
    ve("tn-3-3b", [bang(["ngay"], [[n] for n in ngay], "mỗi hàng là một đơn",
                        to_hang={i: "xanh" for i, n in enumerate(ngay) if n[5:7] == "02"})],
       "đếm số đơn trong tháng 2", [gia(sum(1 for n in ngay if n[5:7] == "02"), "so_don_t2", to="xanh")])


# Bảng bé để vẽ chuỗi bốn việc: lọc, chia nhóm, cộng, xếp
def cac_buoc(hang, thang, cot_nhom):
    mau = dict(zip(sorted({h[0] for h in hang if h[1] == thang}), ["lam", "hong"]))
    giu = [h for h in hang if h[1] == thang]
    tong = dict(sorted(cong(giu, 0, 2).items()))
    xep = lon_truoc(tong)
    cot = [cot_nhom, "thang", "tien"]
    return {
        "loc": [bang(cot, hang, to_hang={i: "xanh" if h[1] == thang else "xam" for i, h in enumerate(hang)})],
        "chia": [bang(cot, [h for h in giu if h[0] == k], to_hang={i: mau[k] for i in range(len(giu))}) for k in mau],
        "giu": [bang(cot, giu)],
        "cong": [bang([cot_nhom, "tổng tiền"], list(tong.items()), to_hang={i: mau[k] for i, k in enumerate(tong)})],
        "xep": [bang([cot_nhom, "tổng tiền"], xep, to_hang={i: mau[k] for i, (k, _) in enumerate(xep)})],
    }


def hai_hang(ten, tren, duoi):
    """Bốn bước xếp thành hai hàng, để chữ đủ to trên slide."""
    anh = []
    for i, buoc in enumerate((tren, duoi)):
        chuoi(f"{ten}-tam{i}", buoc)
        p = DAY / f"{ten}-tam{i}.png"
        anh.append(Image.open(p).convert("RGB"))
        p.unlink()
    im = Image.new("RGB", (max(a.width for a in anh), sum(a.height for a in anh)), "#ffffff")
    y = 0
    for a in anh:
        im.paste(a, ((im.width - a.width) // 2, y))
        y += a.height
    im.quantize(96).save(DAY / f"{ten}.png", optimize=True)


def bon_bang():
    # Trong slide 3.3c: tháng 12, theo danh mục
    b = cac_buoc([["Gia dụng", 12, 40], ["Sách", 12, 90], ["Sách", 11, 30], ["Gia dụng", 12, 50], ["Sách", 12, 40]], 12, "danh_muc")
    hai_hang("y-3-3c", [("1. Giữ tháng 12", b["loc"]), ("2. Chia theo nhóm", b["chia"])],
             [("3. Cộng mỗi nhóm", b["cong"]), ("4. Lớn đứng trước", b["xep"])])
    # Việc tự làm c2: tháng 2, theo sản phẩm (số nhỏ, khác dữ liệu thật)
    hang = [["Bút", 2, 20], ["Vở", 2, 50], ["Vở", 1, 30], ["Bút", 2, 10], ["Vở", 2, 40]]
    b = cac_buoc(hang, 2, "san_pham")
    hai_hang("tn-3-3c", [("1. Giữ tháng 2", b["loc"]), ("2. Chia theo sản phẩm", b["chia"])],
             [("3. Cộng mỗi nhóm", b["cong"]), ("4. Lớn đứng trước", b["xep"])])
    # slide chỉ cần bảng đầu và bảng cuối; các bảng ở giữa nằm trong sổ tay
    chuoi("tn-3-3c-slide", [("Có gì: đơn cả năm", b["loc"]), ("Cần ra: tiền tháng 2, lớn đứng trước", b["xep"])])
    chuoi("tn-3-3c-1", [("Cả năm", b["loc"]), ("don_t2: chỉ tháng 2", b["giu"])])
    chuoi("tn-3-3c-2", [("don_t2", b["giu"]), ("Chia theo sản phẩm", b["chia"]), ("tong_t2: cộng mỗi nhóm", b["cong"])])
    chuoi("tn-3-3c-3", [("tong_t2", b["cong"]), ("tien_t2: lớn đứng trước", b["xep"])])


def bai_tap():
    hang = [["Bánh", 2, 15], ["Trà", None, 30], ["Kem", 3, 10]]
    cot = ["san_pham", "so_luong", "don_gia"]
    ve("bt-3-1", [bang(cot, hang, "bang")], "thêm cột doanh thu vào một bản chép, bảng gốc giữ nguyên",
       [bang(cot + ["doanh_thu"], [h + [None if h[1] is None else h[1] * h[2]] for h in hang], "bản mới", to_cot={3: "xanh"})])
    hang = [["Trà sữa", "Đồ uống"], ["Bánh mì", "Đồ ăn"], ["Cà phê", "Đồ uống"]]
    cot = ["mon", "danh_muc"]
    ve("bt-3-2", [bang(cot, hang, "bang", to_hang={i: "xanh" if h[1] == "Đồ uống" else "xam" for i, h in enumerate(hang)}),
                  gia('"Đồ uống"', "ten")],
       "giữ các hàng có danh mục đúng bằng tên đã cho",
       [bang(cot, [h for h in hang if h[1] == "Đồ uống"], "kết quả", to_hang={0: "xanh", 1: "xanh"})])
    hang = [["Trà", 1, 20], ["Kem", None, None], ["Bánh", 2, 15], ["Sữa", 3, None]]
    cot = ["mon", "so_ly", "gia"]
    ti = {c: tron(sum(1 for h in hang if h[j] is None) / len(hang)) for j, c in enumerate(cot)}
    ve("bt-3-3", [bang(cot, hang, "bang")], "mỗi cột: phần ô bị trống, là số từ 0 đến 1", [tu_dien(ti, "tỉ lệ ô trống", to="xanh")])
    hang = [["Bánh", 20], ["Trà", 50], ["Bánh", 70], ["Kem", 30]]
    mau = {"Bánh": "hong", "Trà": "lam", "Kem": "vang"}
    kq = lon_truoc(cong(hang, 0, 1))
    ve("bt-3-4", [bang(["danh_muc", "doanh_thu"], hang, "bang", to_hang={i: mau[h[0]] for i, h in enumerate(hang)})],
       "tổng doanh thu mỗi danh mục, lớn đứng trước",
       [bang(["danh_muc", "tổng"], kq, "kết quả", to_hang={i: mau[k] for i, (k, _) in enumerate(kq)})])
    don = [["K1", 2, 10], ["K2", 1, 50], ["K9", 3, 10], ["K1", 1, 20]]
    kh = {"K1": "Huế", "K2": "Vinh", "K3": "Đà Lạt"}
    tong = cong([[kh[m], n * g] for m, n, g in don if m in kh], 0, 1)
    mau = {"Huế": "lam", "Vinh": "hong"}
    chuoi("bt-3-5", [("don", [bang(["ma_kh", "so_luong", "don_gia"], don, to_hang={i: "xam" for i, h in enumerate(don) if h[0] not in kh})]),
                     ("kh", [bang(["ma_kh", "thanh_pho"], list(kh.items()))]),
                     ("Cần: mỗi thành phố thu bao nhiêu", [bang(["thanh_pho", "doanh thu"], lon_truoc(tong), to_hang={i: mau[k] for i, (k, _) in enumerate(lon_truoc(tong))}),
                                                           chu("chỉ tính đơn của khách\ncó trong kh, lớn trước")])], cung_vao=(0,))
    ve("bt-3-thu", [gia(sum(n * g for _, n, g in don), "tổng cả bảng đơn", to="lam"),
                    gia(sum(tong.values()), "tổng theo thành phố", to="hong")],
       "hai con số không khớp: tìm lý do",
       [chu("1. Chênh nhau bao nhiêu?\n2. Đơn nào gây ra?\n3. Nên báo sếp thế nào?", "viết 3-4 câu")])


def y_chinh():
    """Hình ý chính của Bài 3.2c: năm câu hỏi, năm hình dạng bảng."""
    g = [[2, 15], [3, 10]]
    hang = [["Bánh", 20], ["Trà", 50], ["Bánh", 70]]
    trong = [[1, None], [2, 5]]
    return cot_viec("y-3-2c", [
        ("1. Thêm cột", bang(["sl", "giá"], g), bang(["sl", "giá", "thu"], [h + [h[0] * h[1]] for h in g], to_cot={2: "xanh"}), "thêm một cột"),
        ("2. Lọc hàng", bang(["mục", "thu"], hang, to_hang={1: "xam"}), bang(["mục", "thu"], [h for h in hang if h[0] == "Bánh"]), "ít hàng hơn"),
        ("3. Ô trống", bang(["a", "b"], trong), tu_dien({c: tron(sum(1 for h in trong if h[j] is None) / 2) for j, c in enumerate("ab")}), "mỗi cột một số"),
        ("4. Theo nhóm", bang(["mục", "thu"], hang, to_hang={0: "hong", 1: "lam", 2: "hong"}),
         bang(["mục", "tổng"], lon_truoc(cong(hang, 0, 1)), to_hang={0: "hong", 1: "lam"}), "mỗi nhóm một số"),
        ("5. Hai bảng", bang(["khách", "thu"], [["K1", 30], ["K2", 50]]),
         bang(["khách", "thu", "nơi"], [["K1", 30, "Huế"], ["K2", 50, "Vinh"]], to_cot={2: "xanh"}), "ghép rồi cộng theo nơi"),
    ])


if __name__ == "__main__":
    thu_ngay()
    bai_tap()
    bon_bang()
    print("tâm y-3-2c:", y_chinh())
    for nb, o, h, mt in [
        ("bai-3-1", "nam_hang = None", "tn-3-1a", "Bảng 4 đơn; cần ra các hàng đầu tiên"),
        ("bai-3-1", "dat_tien = None", "tn-3-1b", "Bảng 4 đơn; cần giữ đơn giá từ 300 và hai cột"),
        ("bai-3-1", "don_du = None", "tn-3-1c", "Bảng có ô trống; cần ra bảng đủ dữ liệu và số hàng đã mất"),
        ("bai-3-2", "gia_tb = None", "tn-3-2a", "Bảng đơn; cần ra đơn giá trung bình mỗi danh mục, giảm dần"),
        ("bai-3-2", "chua_mua = None", "tn-3-2b", "Bảng khách và bảng đơn; cần ra khách chưa có đơn"),
        ("bai-3-2", "ve_moi = None", "tn-3-2c", "Bảng vé; cần ra bản chép có cột tổng, bảng cũ không đổi"),
        ("bai-3-3", "dem_sp = None", "tn-3-3a", "Sáu đơn; cần ra số đơn của mỗi sản phẩm"),
        ("bai-3-3", "so_don_t2 = None", "tn-3-3b", "Bốn đơn có ngày; cần đếm đơn tháng 2"),
        ("bai-3-3", "\ndon_t2 = None", "tn-3-3c", "Bốn bảng: giữ tháng 2, chia nhóm, cộng, xếp lớn trước"),
        ("bai-3-3", "\ndon_t2 = None", "tn-3-3c-1", "Bảng cả năm; cần ra các đơn tháng 2"),
        ("bai-3-3", "\ntong_t2 = None", "tn-3-3c-2", "Đơn tháng 2 được chia theo sản phẩm rồi cộng"),
        ("bai-3-3", "\ntien_t2 = None", "tn-3-3c-3", "Bảng tổng được xếp lại, lớn đứng trước"),
    ]:
        chen(nb, o, h, mt)
    lam_moi("bai-tap-m3")
