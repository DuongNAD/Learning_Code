"""Vẽ hình đề bài "Có gì -> Cần ra gì" và chèn hình vào notebook.

Dùng cho người soạn khóa học. Ví dụ:

    from ve_de_bai import day, bang, tu_dien, gia, chu, anh, ve, chen
    ve("bt-2-2", [day([28, 31, 30], "mang_c", to={0: "xam", 1: "xanh", 2: "xanh"}), gia(30, "nguong")],
       "giữ ngày từ 30 độ trở lên", [day([31, 30], "kết quả", to="xanh")])
    chen("bai-2-1", "nong = nhiet_do", "bt-2-2", "Có dãy 28, 31, 30; cần ra 31, 30")

Màu: xanh = giữ lại hoặc kết quả, vang = chỗ cần nhìn, xam = bị bỏ, lam và hong = nhóm.
"""
import base64
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DAY = Path(__file__).resolve().parent
NB = DAY.parent.parent / "notebooks"
S = 2                                   # vẽ gấp đôi cho nét
F = "C:/Windows/Fonts/"
MAU = {"trang": "#ffffff", "xanh": "#bbf7d0", "vang": "#fde68a", "xam": "#e2e8f0", "lam": "#bfdbfe", "hong": "#fbcfe8"}
MUC, NHAT, VIEN = "#0f172a", "#64748b", "#94a3b8"


def _f(co, dam=False, code=False):
    ten = ("consolab.ttf" if dam else "consola.ttf") if code else ("segoeuib.ttf" if dam else "segoeui.ttf")
    return ImageFont.truetype(F + ten, int(co * S))


_do = ImageDraw.Draw(Image.new("RGB", (4, 4)))


def _rong(t, font):
    return max(_do.textlength(d, font=font) for d in str(t).split("\n")) / S


def _so(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, float):
        return f"{v:g}"
    return str(v)


def _mau(to, k):
    if isinstance(to, str):
        return MAU[to]
    return MAU[(to or {}).get(k, "trang")]


class _Khoi:
    """Một khối trong hình: biết kích thước và biết tự vẽ."""

    def __init__(self, w, h, ve, ten=""):
        self.ten, self._ve = ten, ve
        self.w, self.h = max(w, _rong(ten, _f(19, True, True)) if ten else 0), h + (32 if ten else 0)

    def ve(self, d, x, y):
        if self.ten:
            d.text((x * S, y * S), self.ten, font=_f(19, True, True), fill="#1d4ed8")
            y += 32
        self._ve(d, x, y)


def _o(d, x, y, w, h, t, mau, dam=False, code=False, co=21, vien=VIEN, chu=MUC):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], 8 * S, fill=mau, outline=vien, width=int(1.5 * S))
    d.text(((x + w / 2) * S, (y + h / 2) * S), _so(t), font=_f(co, dam, code), fill=chu, anchor="mm")


def day(gt, ten="", to=None, chi_so=False):
    """Một dãy ô: list, mảng, Series. to = màu chung hoặc {vị trí: màu}. chi_so=True viết 0, 1, 2 dưới ô."""
    gt = list(gt)
    w = max([54] + [_rong(_so(v), _f(21)) + 26 for v in gt])

    def v(d, x, y):
        for i, g in enumerate(gt):
            _o(d, x + i * (w + 6), y, w, 48, g, _mau(to, i))
            if chi_so:
                d.text(((x + i * (w + 6) + w / 2) * S, (y + 62) * S), str(i), font=_f(16, code=True), fill=NHAT, anchor="mm")
    return _Khoi(len(gt) * (w + 6) - 6 if gt else 54, 48 + (26 if chi_so else 0), v, ten)


def bang(cot, hang, ten="", to_hang=None, to_cot=None, to_o=None, chi_so=None):
    """Một bảng. hang = list các hàng. None hiện thành ô trống. to_hang/to_cot/to_o = {vị trí: màu}. chi_so = nhãn hàng."""
    ws = [max([44] + [_rong(_so(r[j]), _f(19)) + 24 for r in hang] + [_rong(c, _f(18, True)) + 24]) for j, c in enumerate(cot)]
    w0 = max(_rong(c, _f(17)) for c in chi_so) + 16 if chi_so else 0

    def v(d, x, y):
        cx = x + w0
        for j, c in enumerate(cot):
            d.rectangle([cx * S, y * S, (cx + ws[j]) * S, (y + 38) * S], fill="#1e293b", outline="#1e293b")
            d.text(((cx + ws[j] / 2) * S, (y + 19) * S), c, font=_f(18, True), fill="#ffffff", anchor="mm")
            cx += ws[j]
        for i, r in enumerate(hang):
            cx, cy = x + w0, y + 38 + i * 38
            if chi_so:
                d.text(((x + w0 - 10) * S, (cy + 19) * S), str(chi_so[i]), font=_f(17), fill=NHAT, anchor="rm")
            for j, g in enumerate(r):
                m = (to_o or {}).get((i, j)) or (to_hang or {}).get(i) or (to_cot or {}).get(j) or "trang"
                d.rectangle([cx * S, cy * S, (cx + ws[j]) * S, (cy + 38) * S], fill=MAU[m], outline=VIEN, width=S)
                if g is None:
                    d.text(((cx + ws[j] / 2) * S, (cy + 19) * S), "trống", font=_f(16), fill="#dc2626", anchor="mm")
                else:
                    d.text(((cx + ws[j] / 2) * S, (cy + 19) * S), _so(g), font=_f(19), fill=NHAT if m == "xam" else MUC, anchor="mm")
                cx += ws[j]
    return _Khoi(w0 + sum(ws), 38 * (len(hang) + 1), v, ten)


def tu_dien(dl, ten="", to=None):
    """Một dict: mỗi khóa một dòng, khóa bên trái, giá trị bên phải."""
    a = max(_rong(_so(k), _f(20, True)) for k in dl) + 28
    b = max(_rong(_so(v), _f(20)) for v in dl.values()) + 28

    def v(d, x, y):
        for i, (k, g) in enumerate(dl.items()):
            _o(d, x, y + i * 48, a, 42, k, MAU["lam"], True, co=20)
            d.line([((x + a + 6) * S, (y + i * 48 + 21) * S), ((x + a + 26) * S, (y + i * 48 + 21) * S)], fill=VIEN, width=2 * S)
            _o(d, x + a + 32, y + i * 48, b, 42, g, _mau(to, k), co=20)
    return _Khoi(a + b + 32, len(dl) * 48 - 6, v, ten)


def gia(v0, ten="", to="vang"):
    """Một giá trị đơn: số, chữ, True hoặc False."""
    w = max(70, _rong(_so(v0), _f(26, True)) + 36)
    return _Khoi(w, 56, lambda d, x, y: _o(d, x, y, w, 56, v0, MAU[to], True, co=26), ten)


def chu(t, ten=""):
    """Chữ hiện trên màn hình (kết quả của print), nền tối."""
    ds = str(t).split("\n")
    w, h = max(_rong(x, _f(19, code=True)) for x in ds) + 36, len(ds) * 28 + 24

    def v(d, x, y):
        d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], 10 * S, fill="#0f172a")
        for i, dong in enumerate(ds):
            d.text(((x + 18) * S, (y + 26 + i * 28) * S), dong, font=_f(19, code=True), fill="#e2e8f0", anchor="lm")
    return _Khoi(w, h, v, ten)


def anh(file, ten="", rong=380):
    """Một ảnh có sẵn, ví dụ biểu đồ đích cần vẽ. file = tên file trong code/hinh hoặc đường dẫn đủ."""
    p = Path(file)
    im = Image.open(p if p.is_absolute() else DAY / p).convert("RGB")
    h = rong * im.height / im.width
    im = im.resize((int(rong * S), int(h * S)), Image.LANCZOS)
    return _Khoi(rong, h, lambda d, x, y: d._image.paste(im, (int(x * S), int(y * S))), ten)


def _ngat(t, font, toi_da):
    ra, dong = [], ""
    for tu in t.split():
        if dong and _rong(dong + " " + tu, font) > toi_da:
            ra.append(dong)
            dong = tu
        else:
            dong = (dong + " " + tu).strip()
    return ra + [dong]


def ve(ten, vao, viec, ra, nhan=("Có gì", "Cần ra gì"), doc=None):
    """Vẽ hình và lưu code/hinh/<ten>.png. vao, ra = danh sách khối. viec = việc phải làm, nói bằng lời, không nói tên hàm."""
    cach, le, dau = 18, 30, 44
    wa, wb = max(k.w for k in vao), max(k.w for k in ra)
    ha, hb = (sum(k.h for k in ks) + cach * (len(ks) - 1) for ks in (vao, ra))
    f_viec = _f(20, True)
    wa, wb = max(wa, _rong(nhan[0], _f(20, True)) + 10), max(wb, _rong(nhan[1], _f(20, True)) + 10)
    if doc is None:
        doc = wa + wb + 230 > 1080
    if not doc:
        ds = _ngat(viec, f_viec, 200)
        wm = max(150, max(_rong(x, f_viec) for x in ds) + 20)
        W, H = le * 2 + wa + wm + wb + 40, le * 2 + dau + max(ha, hb, len(ds) * 28 + 50)
    else:
        ds = _ngat(viec, f_viec, max(360, max(wa, wb) - 80))
        wm = 0
        W, H = le * 2 + max(wa, wb, max(_rong(x, f_viec) for x in ds) + 60), le * 2 + dau * 2 + ha + hb + max(70, len(ds) * 28 + 24)
    W0, W = W, max(W, 620)
    im = Image.new("RGB", (int(W * S), int(H * S)), "#ffffff")
    d = ImageDraw.Draw(im)
    ox = le + (W - W0) / 2

    def cot(ks, nh, x, y, w, tong, cao, mau):
        d.text((x * S, y * S), nh, font=_f(20, True), fill=mau)
        yy = y + dau + max(0, (cao - tong) / 2)
        for k in ks:
            k.ve(d, x, yy)
            yy += k.h + cach

    def mui(x1, y1, x2, y2):
        d.line([(x1 * S, y1 * S), (x2 * S, y2 * S)], fill="#2563eb", width=4 * S)
        if x1 != x2:
            d.polygon([((x2 + 14) * S, y2 * S), ((x2 - 4) * S, (y2 - 11) * S), ((x2 - 4) * S, (y2 + 11) * S)], fill="#2563eb")
        else:
            d.polygon([(x2 * S, (y2 + 14) * S), ((x2 - 11) * S, (y2 - 4) * S), ((x2 + 11) * S, (y2 - 4) * S)], fill="#2563eb")

    if not doc:
        cao = H - 2 * le - dau
        cot(vao, nhan[0], ox, le, wa, ha, cao, "#1d4ed8")
        xm, ym = ox + wa + 20, le + dau + cao / 2
        for i, x in enumerate(ds):
            d.text(((xm + wm / 2) * S, (ym - 22 - (len(ds) - 1 - i) * 28) * S), x, font=f_viec, fill=MUC, anchor="mm")
        mui(xm + 8, ym + 8, xm + wm - 22, ym + 8)
        cot(ra, nhan[1], xm + wm + 20, le, wb, hb, cao, "#15803d")
    else:
        cot(vao, nhan[0], ox, le, wa, ha, ha, "#1d4ed8")
        y = le + dau + ha + 12
        hv = max(70, len(ds) * 28 + 24) - 24
        mui(ox + 16, y, ox + 16, y + hv - 16)
        for i, x in enumerate(ds):
            d.text(((ox + 44) * S, (y + hv / 2 - (len(ds) - 1) * 14 + i * 28) * S), x, font=f_viec, fill=MUC, anchor="lm")
        cot(ra, nhan[1], ox, y + hv + 12, wb, hb, hb, "#15803d")
    if H > 0.62 * W or W > 1120:
        print(f"{ten}: hình {W:.0f}x{H:.0f} sẽ có chữ nhỏ trên slide; bớt cột, bớt hàng (3-4 hàng là đủ) hoặc rút ngắn chữ.")
    im.quantize(96).save(DAY / f"{ten}.png", optimize=True)
    return DAY / f"{ten}.png"


def chen(notebook, o_code, hinh, mo_ta, loi=""):
    """Chèn hình ngay trước ô code DUY NHẤT có chứa chuỗi o_code. Chạy lại thì thay hình cũ, không chèn thêm.

    mo_ta = chữ thay thế cho hình. loi = một câu đề bài hiện phía trên hình (nên có)."""
    p = NB / f"{notebook}.ipynb"
    nb = json.loads(p.read_text(encoding="utf-8"))
    cs = [c for c in nb["cells"] if c.get("metadata", {}).get("hinh") != hinh]
    vt = [i for i, c in enumerate(cs) if c["cell_type"] == "code" and o_code in "".join(c["source"]) and "assert " not in "".join(c["source"])]
    if len(vt) != 1:
        raise SystemExit(f"{notebook}: tìm thấy {len(vt)} ô code chứa {o_code!r}, cần đúng 1")
    b64 = base64.b64encode((DAY / f"{hinh}.png").read_bytes()).decode()
    nguon = (loi + "\n\n" if loi else "") + f"![{mo_ta}](data:image/png;base64,{b64})"
    o = {"cell_type": "markdown", "metadata": {"hinh": hinh}, "source": nguon.splitlines(keepends=True)}
    if any("id" in c for c in cs):
        o["id"] = hinh[:60]
    nb["cells"] = cs[:vt[0]] + [o] + cs[vt[0]:]
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
