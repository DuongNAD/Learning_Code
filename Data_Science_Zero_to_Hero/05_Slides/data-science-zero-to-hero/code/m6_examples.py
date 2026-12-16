"""Ví dụ Module 6: SQL với SQLite.

Dữ liệu: data/don_hang.csv, data/khach_hang.csv (Module 3)
và data/ban_hang.csv (Module 4), đều MÔ PHỎNG; đơn giá:
nghìn đồng. SQLite đi kèm Python (thư viện sqlite3).
Chạy: python m6_examples.py
"""
import sqlite3
from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent / "data"


def tao_csdl():
    """Nạp ba file CSV thành ba bảng SQLite trong RAM."""
    conn = sqlite3.connect(":memory:")
    for ten in ["don_hang", "khach_hang", "ban_hang"]:
        bang = pd.read_csv(DATA / f"{ten}.csv").convert_dtypes()
        bang.to_sql(ten, conn, index=False)
    return conn


def hoi(conn, sql):
    """Chạy một câu SQL, nhận kết quả là một DataFrame."""
    return pd.read_sql(sql, conn)


SQL_XEM = "SELECT * FROM don_hang LIMIT 5"

SQL_LOC = """
SELECT ma_don, san_pham, so_luong
FROM don_hang
WHERE so_luong >= 8
ORDER BY so_luong DESC
"""

SQL_NULL_SAI = """
SELECT ma_don FROM don_hang
WHERE so_luong = NULL
"""

SQL_NULL_DUNG = """
SELECT ma_don FROM don_hang
WHERE so_luong IS NULL
"""

SQL_DEM = """
SELECT COUNT(*) AS moi_hang, COUNT(so_luong) AS co_so_luong
FROM don_hang
"""

SQL_NHOM = """
SELECT ma_kh, COUNT(*) AS so_don
FROM don_hang
GROUP BY ma_kh
HAVING COUNT(*) >= 3
ORDER BY so_don DESC, ma_kh
"""

SQL_JOIN = """
SELECT d.ma_don, d.ma_kh, k.ten, k.thanh_pho
FROM don_hang AS d
JOIN khach_hang AS k ON d.ma_kh = k.ma_kh
"""

SQL_LEFT = """
SELECT d.ma_don, d.ma_kh, k.ten
FROM don_hang AS d
LEFT JOIN khach_hang AS k ON d.ma_kh = k.ma_kh
WHERE k.ten IS NULL
"""

SQL_CUA_SO = """
SELECT ma_don, danh_muc, so_luong,
       SUM(so_luong) OVER (PARTITION BY danh_muc) AS tong_dm
FROM don_hang
ORDER BY ma_don
"""


# ---------- Mô phỏng: SQL làm gì bên trong ----------
# Các hàm dưới viết bằng Python thuần để XEM từng bước.
# SQLite thật làm khác và nhanh hơn nhiều, nhưng kết quả
# giống nhau với các câu hỏi đơn giản này.

def doc_bang(ten, cac_cot):
    """Đọc CSV thành list dict; ô trống thành None."""
    bang = pd.read_csv(DATA / f"{ten}.csv").convert_dtypes()
    hang = []
    for h in bang[cac_cot].to_dict("records"):
        hang.append({k: None if pd.isna(v) else v
                     for k, v in h.items()})
    return hang


def so_sanh(a, phep, b):
    """So sánh kiểu SQL: có NULL thì kết quả là NULL."""
    if a is None or b is None:
        return None
    if phep == ">":
        return a > b
    return a == b


def where(hang, cot, phep, gia_tri):
    """WHERE: xét từng hàng, chỉ giữ hàng cho True."""
    giu = []
    for h in hang:
        kq = so_sanh(h[cot], phep, gia_tri)
        if kq is True:
            giu.append(h["ma_don"])
    return giu


def group_by_sum(hang, khoa, cot):
    """GROUP BY khoa, SUM(cot): mỗi nhóm một ngăn."""
    ngan = {}
    for h in hang:
        k = h[khoa]
        if k not in ngan:
            ngan[k] = 0
        if h[cot] is not None:  # SUM bỏ qua NULL
            ngan[k] = ngan[k] + h[cot]
    return ngan


def inner_join(trai, phai, khoa):
    """INNER JOIN: thử mọi cặp, giữ cặp khớp khóa."""
    ghep = []
    for a in trai:
        for b in phai:
            if a[khoa] == b[khoa]:
                ghep.append((a["ma_don"], b["ten"]))
    return ghep


if __name__ == "__main__":
    conn = tao_csdl()
    print(hoi(conn, SQL_XEM))
    print(hoi(conn, SQL_LOC))
    print(len(hoi(conn, SQL_NULL_SAI)), hoi(conn, SQL_NULL_DUNG))
    print(hoi(conn, SQL_DEM))
    print(hoi(conn, SQL_NHOM))
    print(hoi(conn, SQL_JOIN).shape, hoi(conn, SQL_LEFT))
    print(hoi(conn, SQL_CUA_SO).head(4))

    # So với pandas: cùng câu hỏi, cùng kết quả
    df = pd.read_csv(DATA / "don_hang.csv")
    dem = df.groupby("ma_kh")["ma_don"].count()
    print(dem[dem >= 3].sort_values(ascending=False))

    hang = doc_bang("don_hang", ["ma_don", "so_luong"])[:6]
    print(where(hang, "so_luong", ">", 2))
    print(where(hang, "so_luong", "=", None))
