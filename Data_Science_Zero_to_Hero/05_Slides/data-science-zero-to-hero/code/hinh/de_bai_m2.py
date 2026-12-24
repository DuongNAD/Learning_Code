"""Hình đề bài Module 2 (NumPy): "Thử ngay", việc tự làm ở Bước 3, 5 bài tập và hình ý chính.

Chạy lại: PYTHONUTF8=1 python de_bai_m2.py
(vẽ hình, chèn vào bai-2-1, bai-2-2 và làm mới hình trong bai-tap-m2.ipynb)

Kết quả trong hình do máy tính ra bằng Python thuần, không dùng NumPy, để file này không thành lời giải.
"""
import base64
import json
from statistics import fmean, pstdev

from PIL import Image, ImageDraw

from ve_de_bai import (DAY, MAU, MUC, NB, NHAT, VIEN, S, _f, _Khoi, _rong, bang, chen, chu, day, gia, tu_dien, ve)


def lam_moi(notebook):
    """Thay ảnh trong các ô markdown có metadata "hinh" bằng hình mới vẽ."""
    p = NB / f"{notebook}.ipynb"
    if not p.exists():
        return
    nb = json.loads(p.read_text(encoding="utf-8"))
    for c in nb["cells"]:
        h = c.get("metadata", {}).get("hinh")
        if h:
            dau = "".join(c["source"]).split("](data:")[0]
            b64 = base64.b64encode((DAY / f"{h}.png").read_bytes()).decode()
            c["source"] = f"{dau}](data:image/png;base64,{b64})".splitlines(keepends=True)
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def _mui(d, x1, y1, x2, y2):
    d.line([(x1 * S, y1 * S), (x2 * S, y2 * S)], fill="#2563eb", width=4 * S)
    if y1 == y2:
        d.polygon([((x2 + 9) * S, y2 * S), ((x2 - 3) * S, (y2 - 9) * S), ((x2 - 3) * S, (y2 + 9) * S)], fill="#2563eb")
    else:
        d.polygon([(x2 * S, (y2 + 9) * S), ((x2 - 9) * S, (y2 - 3) * S), ((x2 + 9) * S, (y2 - 3) * S)], fill="#2563eb")


def _luu(im, ten):
    im.quantize(96).save(DAY / f"{ten}.png", optimize=True)


def chuoi(ten, buoc, cung_vao=()):
    """Các bước nối tiếp từ trái sang phải. buoc = [(chữ trên đầu, [khối, ...])]. Trả về tâm x (%) mỗi bước.

    cung_vao = các bước i đứng cạnh bước i + 1 như hai thứ cùng có sẵn: vẽ dấu cộng thay cho mũi tên."""
    ws = [max(max(k.w for k in ks), _rong(t, _f(19, True)) + 8) for t, ks in buoc]
    hs = [sum(k.h for k in ks) + 12 * (len(ks) - 1) for _, ks in buoc]
    W, H = 48 + sum(ws) + 46 * (len(buoc) - 1), 96 + max(hs)
    im = Image.new("RGB", (int(W * S), int(H * S)), "#ffffff")
    d = ImageDraw.Draw(im)
    x, tam = 24, []
    for i, ((t, ks), w, h) in enumerate(zip(buoc, ws, hs)):
        d.text(((x + w / 2) * S, 36 * S), t, font=_f(19, True), fill="#1d4ed8", anchor="mm")
        y = 70 + (max(hs) - h) / 2
        for k in ks:
            k.ve(d, x + (w - k.w) / 2, y)
            y += k.h + 12
        tam.append(round(100 * (x + w / 2) / W))
        if i in cung_vao:
            d.text(((x + w + 23) * S, (70 + max(hs) / 2) * S), "+", font=_f(34, True), fill="#2563eb", anchor="mm")
        elif i < len(buoc) - 1:
            _mui(d, x + w + 10, 70 + max(hs) / 2, x + w + 30, 70 + max(hs) / 2)
        x += w + 46
    _luu(im, ten)
    return tam


def cot_viec(ten, cac_viec):
    """Năm việc đặt cạnh nhau: trên là thứ đang có, dưới là hình dạng của kết quả. cac_viec = [(tên, vào, ra, ghi chú)]."""
    ws = [max(v.w, r.w, _rong(t, _f(19, True)), _rong(g, _f(16))) + 16 for t, v, r, g in cac_viec]
    hv, hr = max(v.h for _, v, _, _ in cac_viec), max(r.h for _, _, r, _ in cac_viec)
    W, H = 40 + sum(ws) + 14 * (len(cac_viec) - 1), 70 + hv + 56 + hr + 64
    H += 44   # chừa chỗ phía trên cho ghim số của slide
    im = Image.new("RGB", (int(W * S), int(H * S)), "#ffffff")
    d = ImageDraw.Draw(im)
    x, tam = 20, []
    for (t, v, r, g), w in zip(cac_viec, ws):
        d.rounded_rectangle([x * S, 58 * S, (x + w) * S, (H - 14) * S], 12 * S, outline=VIEN, width=S)
        d.text(((x + w / 2) * S, 84 * S), t, font=_f(19, True), fill="#1d4ed8", anchor="mm")
        v.ve(d, x + (w - v.w) / 2, 114 + (hv - v.h) / 2)
        _mui(d, x + w / 2, 114 + hv + 12, x + w / 2, 114 + hv + 38)
        r.ve(d, x + (w - r.w) / 2, 114 + hv + 56 + (hr - r.h) / 2)
        d.text(((x + w / 2) * S, (H - 40) * S), g, font=_f(16), fill=NHAT, anchor="mm")
        tam.append(round(100 * (x + w / 2) / W))
        x += w + 14
    _luu(im, ten)
    return tam


def tron(x, n=2):
    return int(x) if float(x).is_integer() else round(x, n)


def do_f(c):
    return tron(c * 1.8 + 32, 1)


def chuan(ds):
    m, s = fmean(ds), pstdev(ds)
    return [tron((x - m) / s) + 0 for x in ds]


def thu_ngay():
    # Bài 2.1, Phần a
    buoc = [2000, 6000, 9000]
    ve("tn-2-1a", [day(buoc, "buoc")], "đổi số bước thành số nghìn bước", [day([tron(b / 1000) for b in buoc], "nghin_buoc", to="xanh")])
    # Phần b
    buoc = [4000, 15000, 10000, 7000]
    giu = [b for b in buoc if b >= 10000]
    ve("tn-2-1b", [day(buoc, "buoc", to={i: "xanh" if b in giu else "xam" for i, b in enumerate(buoc)})],
       "giữ những ngày đi từ 10000 bước trở lên", [day(giu, "ngay_khoe", to="xanh")])
    # Phần c
    hang = [[2000, 4000, 6000], [9000, 7000, 8000]]
    ve("tn-2-1c", [bang(["ngày 1", "ngày 2", "ngày 3"], hang, "buoc", chi_so=["An", "Bình"])],
       "tính trung bình số bước của mỗi người",
       [bang(["trung bình"], [[tron(fmean(h))] for h in hang], "tb_moi_nguoi", to_cot={0: "xanh"}, chi_so=["An", "Bình"])])
    # Bài 2.2, Phần a
    x, y = [30, 31, 29], [10, 50, 30]
    lx, ly_ = round(pstdev(x), 2), round(pstdev(y), 2)
    ve("tn-2-2a", [day(x, "x (số ly mỗi ngày)"), day(y, "y (số ly mỗi ngày)")],
       "đo độ thất thường của mỗi quán rồi chọn quán đều hơn",
       [tu_dien({"do_lech_x": lx, "do_lech_y": ly_, "quan_deu": '"X"' if lx < ly_ else '"Y"'}, to={"do_lech_x": "xanh", "do_lech_y": "xanh", "quan_deu": "xanh"})])
    # Phần b
    g = [300, 40, 80]
    ve("tn-2-2b", [day(g, "gia (nghìn đồng)")], "giảm mỗi giá 10%, sau đó cộng 15 phí giao",
       [day([tron(v * 90 / 100 + 15) for v in g], "tra", to="xanh")])


def bai_tap():
    c = [10, 20, 30]
    ve("bt-2-1", [day(c, "mang_c (độ C)")], "đổi mọi ô sang độ F", [day([do_f(v) for v in c], "độ F", to="xanh")])
    c = [33, 29, 30]
    ve("bt-2-2", [day(c, "mang_c", to={i: "xanh" if v >= 30 else "xam" for i, v in enumerate(c)}), gia(30, "nguong")],
       "giữ những ngày từ 30 độ trở lên", [day([v for v in c if v >= 30], "kết quả", to="xanh")])
    c = [29, 32, 30, 27]
    ve("bt-2-3", [day(c, "mang_c", to={i: "vang" if v >= 30 else "trang" for i, v in enumerate(c)}), gia(30, "nguong")],
       "đếm xem có mấy ngày từ 30 độ trở lên", [gia(sum(1 for v in c if v >= 30), "số ngày (kiểu int)", to="xanh")])
    t = [[20, 21, 22, 23, 24, 25, 26], [30, 30, 31, 29, 30, 32, 28]]
    thu = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
    ve("bt-2-4", [bang(thu, t, "bang: mỗi hàng là một tuần", to_hang={0: "lam", 1: "hong"}, chi_so=["tuần 1", "tuần 2"])],
       "tính nhiệt độ trung bình của từng tuần",
       [bang(["trung bình"], [[tron(fmean(h))] for h in t], to_hang={0: "lam", 1: "hong"}, chi_so=["tuần 1", "tuần 2"])])
    m = [10, 20, 30]
    kq = chuan(m)
    ve("bt-2-5", [day(m, "mang")], "đưa dãy về thang mới: quanh số 0, độ trải bằng 1",
       [day(kq, "kết quả (làm tròn để dễ nhìn)", to="xanh"),
        chu(f"trung bình: {tron(fmean(kq))}\nđộ lệch chuẩn: {tron(pstdev(kq), 1)}", "kiểm lại")])


def y_chinh():
    """Hình ý chính của Bài 2.2b: năm kiểu câu hỏi cho năm hình dạng kết quả."""
    t = [31, 28, 33]
    nong = {i: "xanh" if v >= 30 else "xam" for i, v in enumerate(t)}
    bang_t = [[31, 28], [33, 30]]
    return cot_viec("y-2-2b", [
        ("1. Đổi đơn vị", day(t), day([do_f(v) for v in t], to="xanh"), "đủ số ô, số khác"),
        ("2. Lọc", day(t, to=nong), day([v for v in t if v >= 30], to="xanh"), "ít ô hơn"),
        ("3. Đếm", day(t, to=nong), gia(sum(1 for v in t if v >= 30), to="xanh"), "còn một số"),
        ("4. Mỗi hàng", bang(["ngày 1", "ngày 2"], bang_t, to_hang={0: "lam", 1: "hong"}),
         bang(["TB"], [[tron(fmean(h))] for h in bang_t], to_hang={0: "lam", 1: "hong"}), "mỗi hàng một số"),
        ("5. Chuẩn hóa", day(t), day(chuan(t), to="xanh"), "quanh số 0"),
    ])


if __name__ == "__main__":
    thu_ngay()
    bai_tap()
    print("tâm y-2-2b:", y_chinh())
    for nb, o, h, mt in [
        ("bai-2-1", "nghin_buoc = None", "tn-2-1a", "Dãy 2000, 6000, 9000 bước; cần ra 2, 6, 9 nghìn bước"),
        ("bai-2-1", "ngay_khoe = None", "tn-2-1b", "Dãy 4 ngày; cần giữ hai ngày từ 10000 bước trở lên"),
        ("bai-2-1", "tb_moi_nguoi = None", "tn-2-1c", "Bảng 2 người 3 ngày; cần ra mỗi người một số trung bình"),
        ("bai-2-2", "quan_deu = None", "tn-2-2a", "Số ly của hai quán; cần ra độ lệch chuẩn từng quán và tên quán đều hơn"),
        ("bai-2-2", "tra = None", "tn-2-2b", "Ba giá tiền; cần ra giá sau khi giảm 10% và cộng 15"),
    ]:
        chen(nb, o, h, mt)
    lam_moi("bai-tap-m2")
