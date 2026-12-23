"""Hình đề bài Module 6: "Thử ngay", việc tự làm ở Bước 3, 5 bài tập và thử thách.

Chạy lại: PYTHONUTF8=1 python de_bai_m6.py
(vẽ hình, chèn vào bai-6-1 ... bai-6-3 và làm mới hình trong bai-tap-m6.ipynb)

Bảng nguồn là số liệu nhỏ tự đặt. Kết quả được tính bằng pandas, không phải bằng SQL,
để file này không thành lời giải. Xanh = hàng được giữ, xám = hàng bị bỏ, lam và hồng = nhóm.
"""
import base64
import json

import pandas as pd

from ve_de_bai import DAY, NB, _Khoi, bang, chen, gia, ve

CAU = "**Việc cần làm trông như hình dưới** (bảng nhỏ làm ví dụ; câu SQL của bạn chạy trên bảng thật)."
NHOM = ["lam", "hong", "vang"]


def doc(cot, hang):
    return pd.DataFrame(hang, columns=cot)


def ve_bang(df, ten="", **kw):
    hang = [[None if pd.isna(v) else (int(v) if isinstance(v, float) else v) for v in r]
            for r in df.astype(object).values.tolist()]
    return bang(list(df.columns), hang, ten, **kw)


def giu(mat_na):
    """Tô xanh hàng được giữ, xám hàng bị bỏ."""
    return {i: "xanh" if g else "xam" for i, g in enumerate(mat_na)}


def theo_nhom(cot):
    thu_tu = list(dict.fromkeys(cot))
    return {i: NHOM[thu_tu.index(v) % 3] for i, v in enumerate(cot)}


def xep(*ks, ngang=True, cach=20):
    """Xếp nhiều khối cạnh nhau hoặc chồng lên nhau."""
    def v(d, x, y):
        for k in ks:
            k.ve(d, x, y)
            if ngang:
                x += k.w + cach
            else:
                y += k.h + cach
    tong = sum(k.w if ngang else k.h for k in ks) + cach * (len(ks) - 1)
    lon = max(k.h if ngang else k.w for k in ks)
    return _Khoi(tong if ngang else lon, lon if ngang else tong, v)


def ket_qua(df, ten="kết quả"):
    return ve_bang(df, ten, to_hang={i: "xanh" for i in range(len(df))})


# ---------- việc tự làm ở Bước 3 ----------
def hinh_thu_ngay():
    t = doc(["ma_don", "san_pham", "so_luong"], [["D21", "Bút chì", 4], ["D22", "Thước", 1], ["D23", "Balo", 2]])
    ve("tn-6-1a", [ve_bang(t, "don_hang", to_cot={0: "xanh", 1: "xanh", 2: "xam"})],
       "lấy mọi đơn, chỉ hai cột", [ket_qua(t[["ma_don", "san_pham"]])])

    t = doc(["ma_don", "san_pham", "don_gia"],
            [["D24", "Áo mưa", 520], ["D22", "Thước", 90], ["D23", "Balo", 450], ["D21", "Đèn", 400]])
    ve("tn-6-1b", [ve_bang(t, "don_hang", to_hang=giu(t["don_gia"] > 400))],
       "giữ đơn giá trên 400, xếp theo mã đơn",
       [ket_qua(t[t["don_gia"] > 400].sort_values("ma_don")[["ma_don", "don_gia"]])])

    t = doc(["ma_don", "ma_kh"], [["D21", "K01"], ["D22", "K02"], ["D23", "K01"], ["D24", "K03"]])
    ve("tn-6-1c", [ve_bang(t, "don_hang", to_hang=giu(t["ma_kh"] == "K01"))],
       "đếm số đơn của khách K01",
       [ket_qua(pd.DataFrame({"so_don": [int((t["ma_kh"] == "K01").sum())]}))])

    t = doc(["ma_don", "ma_kh", "so_luong"],
            [["D21", "K02", 4], ["D22", "K01", 1], ["D23", "K02", 2], ["D24", "K01", 6]])
    g = t.groupby("ma_kh", as_index=False)["so_luong"].sum().rename(columns={"so_luong": "tong"})
    ve("tn-6-2a", [ve_bang(t, "don_hang", to_hang=theo_nhom(t["ma_kh"]))],
       "mỗi khách một hàng, cộng số cái",
       [ve_bang(g, "kết quả", to_hang={0: "hong", 1: "lam"})])

    don = doc(["ma_don", "ma_kh", "danh_muc"],
              [["D21", "K02", "Thời trang"], ["D22", "K01", "Sách"], ["D23", "K09", "Thời trang"],
               ["D24", "K01", "Thời trang"]])
    kh = doc(["ma_kh", "ten"], [["K01", "Lan"], ["K02", "Minh"], ["K03", "Nga"]])
    gop = don.merge(kh, on="ma_kh")
    gop = gop[gop["danh_muc"] == "Thời trang"].sort_values("ma_don")
    ve("tn-6-2b", [xep(ve_bang(don, "don_hang", to_hang=giu(don["ma_don"].isin(gop["ma_don"]))),
                       ve_bang(kh, "khach_hang", to_cot={0: "lam"}))],
       "đơn Thời trang, kèm tên khách",
       [ket_qua(gop[["ma_don", "ten"]])])

    don2 = don[["ma_don", "ma_kh"]]
    thieu = ~kh["ma_kh"].isin(don2["ma_kh"])
    ve("tn-6-2c", [xep(ve_bang(kh, "khach_hang", to_hang=giu(thieu)),
                       ve_bang(don2, "don_hang", to_cot={1: "lam"}))],
       "khách nào chưa có đơn?", [ket_qua(kh[thieu][["ten"]])])

    t = doc(["ma_don", "ma_kh"], [["D21", "K02"], ["D22", "K01"], ["D23", "K02"], ["D24", "K02"]])
    r = t.assign(so_don=t.groupby("ma_kh")["ma_don"].transform("count"))
    ve("tn-6-3a", [ve_bang(t, "don_hang", to_hang=theo_nhom(t["ma_kh"]))],
       "giữ từng đơn, ghi thêm số đơn của khách đó",
       [ve_bang(r, "kết quả", to_hang=theo_nhom(r["ma_kh"]), to_cot={2: "vang"})])

    t = doc(["ma_don", "danh_muc"], [["D21", "Sách"], ["D22", "Đồ ăn"], ["D23", "Sách"], ["D24", "Sách"]])
    r = t.assign(stt=t.groupby("danh_muc").cumcount() + 1)
    ve("tn-6-3b", [ve_bang(t, "don_hang", to_hang=theo_nhom(t["danh_muc"]))],
       "đánh số 1, 2, 3 riêng trong từng danh mục",
       [ve_bang(r, "kết quả", to_hang=theo_nhom(r["danh_muc"]), to_cot={2: "vang"})])

    t = doc(["ma_don", "ma_kh"], [["D21", "K02"], ["D22", "K01"], ["D23", "K02"], ["D24", "K01"]])
    r = t.sort_values("ma_don").drop_duplicates("ma_kh").sort_values("ma_kh")[["ma_kh", "ma_don"]]
    ve("tn-6-3c", [ve_bang(t, "don_hang", to_hang=giu(t["ma_don"].isin(r["ma_don"])))],
       "mỗi khách giữ đơn đầu tiên", [ket_qua(r)])


# ---------- 5 bài tập ----------
def hinh_bai_tap():
    t = doc(["ma_don", "san_pham", "danh_muc", "so_luong"],
            [["D25", "Loa", "Điện tử", 1], ["D22", "Thước", "Văn phòng", 6], ["D21", "Cáp sạc", "Điện tử", 3],
             ["D23", "Balo", "Thời trang", 2]])
    loc = t["danh_muc"] == "Điện tử"
    ve("bt-6-1", [ve_bang(t, "don_hang", to_hang=giu(loc))], "giữ đơn Điện tử, xếp theo mã đơn",
       [ket_qua(t[loc].sort_values("ma_don")[["ma_don", "san_pham", "so_luong"]])])

    t = doc(["ma_don", "so_luong", "don_gia"],
            [["D21", 3, 90], ["D22", None, 15], ["D23", 2, None], ["D24", 1, 200]])
    loc = t["so_luong"].isna() | t["don_gia"].isna()
    ve("bt-6-2", [ve_bang(t, "don_hang", to_hang=giu(loc))], "tìm đơn thiếu một trong hai số",
       [ket_qua(t[loc][["ma_don"]])])

    t = doc(["danh_muc", "so_luong", "don_gia"],
            [["Sách", 2, 50], ["Đồ ăn", 10, 30], ["Sách", 4, 40], ["Đồ ăn", 1, 20]])
    g = (t.assign(doanh_thu=t["so_luong"] * t["don_gia"]).groupby("danh_muc", as_index=False)["doanh_thu"].sum()
         .sort_values("doanh_thu", ascending=False))
    ve("bt-6-3", [ve_bang(t, "don_hang", to_hang=theo_nhom(t["danh_muc"]))],
       "tiền mỗi danh mục, lớn nhất trước",
       [ve_bang(g, "kết quả", to_hang={0: "hong", 1: "lam"})])

    t = doc(["ma_kh", "so_luong", "don_gia"],
            [["K01", 2, 150], ["K02", 1, 450], ["K01", 1, 200], ["K03", 1, 700]])
    g = t.assign(doanh_thu=t["so_luong"] * t["don_gia"]).groupby("ma_kh", as_index=False)["doanh_thu"].sum()
    g = g.sort_values("doanh_thu", ascending=False)
    ve("bt-6-4", [ve_bang(t, "don_hang", to_hang=theo_nhom(t["ma_kh"]))],
       "giữ khách có tổng từ 500 trở lên",
       [ve_bang(g, "tổng của từng khách", to_hang=giu(g["doanh_thu"] >= 500)),
        ket_qua(g[g["doanh_thu"] >= 500])])

    don = doc(["ma_kh", "so_luong", "don_gia"],
              [["K01", 2, 100], ["K02", 1, 450], ["K09", 5, 90], ["K03", 3, 100]])
    kh = doc(["ma_kh", "thanh_pho"], [["K01", "Huế"], ["K02", "Vinh"], ["K03", "Huế"]])
    gop = don.merge(kh, on="ma_kh")
    g = (gop.assign(doanh_thu=gop["so_luong"] * gop["don_gia"]).groupby("thanh_pho", as_index=False)["doanh_thu"]
         .sum().sort_values("doanh_thu", ascending=False))
    ve("bt-6-5", [xep(ve_bang(don, "don_hang", to_hang=giu(don["ma_kh"].isin(kh["ma_kh"]))),
                      ve_bang(kh, "khach_hang", to_cot={0: "lam"}))],
       "tiền theo thành phố, chỉ đơn có khách", [ket_qua(g)])

    # hai hình gộp cho slide
    t = doc(["ma_don", "danh_muc", "so_luong", "don_gia"],
            [["D23", "Điện tử", 1, 90], ["D21", "Điện tử", 3, 40], ["D22", "Sách", None, 15], ["D24", "Sách", 2, None]])
    loc = t["danh_muc"] == "Điện tử"
    thieu = t["so_luong"].isna() | t["don_gia"].isna()
    ve("bt-6-1-2", [ve_bang(t, "don_hang")], "hai câu hỏi, hai bảng kết quả",
       [ket_qua(t[loc].sort_values("ma_don")[["ma_don", "so_luong"]], "Bài tập 1: đơn Điện tử"),
        ket_qua(t[thieu].sort_values("ma_don")[["ma_don"]], "Bài tập 2: đơn thiếu số")])

    don = doc(["ma_kh", "danh_muc", "so_luong", "don_gia"],
              [["K01", "Sách", 2, 100], ["K02", "Điện tử", 1, 900], ["K01", "Điện tử", 1, 200]])
    kh = doc(["ma_kh", "thanh_pho"], [["K01", "Huế"], ["K02", "Vinh"]])
    don_t = don.assign(doanh_thu=don["so_luong"] * don["don_gia"])

    def tong(df, khoa):
        return (df.groupby(khoa, as_index=False)["doanh_thu"].sum().sort_values("doanh_thu", ascending=False))

    k4 = tong(don_t, "ma_kh")
    ve("bt-6-3-5", [ve_bang(don, "don_hang"), ve_bang(kh, "khach_hang")], "cộng tiền theo ba cách",
       [ket_qua(tong(don_t, "danh_muc"), "Bài tập 3: danh mục"),
        ket_qua(k4[k4["doanh_thu"] >= 500], "Bài tập 4: khách từ 500"),
        ket_qua(tong(don_t.merge(kh, on="ma_kh"), "thanh_pho"), "Bài tập 5: thành phố")])


def hinh_thu_thach():
    t = doc(["thang", "san_pham", "doanh_thu"],
            [["01", "Balo", 900], ["01", "Đèn", 700], ["01", "Sổ", 400], ["01", "Bút", 100],
             ["02", "Bút", 800], ["02", "Balo", 600], ["02", "Đèn", 300], ["02", "Sổ", 200]])
    top = t.sort_values(["thang", "doanh_thu"], ascending=[True, False]).groupby("thang").head(3)
    ve("tn-6-3tt", [ve_bang(t, "tổng theo tháng, sản phẩm", to_hang=giu(t.index.isin(top.index)))],
       "mỗi tháng giữ 3 sản phẩm thu nhiều nhất", [ket_qua(top)])


HINH_NB = [
    ("bai-6-1", "sql_1b = ", "tn-6-1a", "Bảng đơn: lấy hai cột mã đơn và sản phẩm"),
    ("bai-6-1", "sql_3b = ", "tn-6-1b", "Bảng đơn: giữ hàng đơn giá trên 400, xếp theo mã đơn"),
    ("bai-6-1", "sql_3c = ", "tn-6-1c", "Bảng đơn: đếm số hàng của khách K01"),
    ("bai-6-2", "sql_3a = ", "tn-6-2a", "Bảng đơn gộp theo khách, cộng số lượng"),
    ("bai-6-2", "sql_3b = ", "tn-6-2b", "Hai bảng: đơn Thời trang kèm tên khách"),
    ("bai-6-2", "sql_3c = ", "tn-6-2c", "Hai bảng: khách chưa có đơn nào"),
    ("bai-6-3", "sql_3a = ", "tn-6-3a", "Mỗi đơn được ghi thêm số đơn của khách"),
    ("bai-6-3", "sql_3b = ", "tn-6-3b", "Đánh số đơn trong từng danh mục"),
    ("bai-6-3", "sql_3c = ", "tn-6-3c", "Mỗi khách giữ đơn đầu tiên"),
    ("bai-6-3", "sql_tt = ", "tn-6-3tt", "Bảng tổng theo tháng và sản phẩm: mỗi tháng giữ 3 hàng"),
]


def lam_moi_bai_tap():
    """Thay ảnh trong các ô có metadata hinh của bai-tap-m6.ipynb."""
    p = NB / "bai-tap-m6.ipynb"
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
    hinh_thu_thach()
    for nb, o, h, mo_ta in HINH_NB:
        chen(nb, o, h, mo_ta, CAU)
    lam_moi_bai_tap()
