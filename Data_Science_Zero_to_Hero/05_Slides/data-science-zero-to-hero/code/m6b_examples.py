"""Ví dụ thêm cho Bài 6.1, 6.2, 6.3 (dữ liệu MÔ PHỎNG).

Dùng lại tao_csdl() và hoi() trong m6_examples.py.
Chạy: python m6b_examples.py
"""
from m6_examples import SQL_CUA_SO, hoi, tao_csdl


# ---------- Bài 6.1 ----------
SQL_DAU = """
SELECT ten, thanh_pho
FROM khach_hang
"""


# ---------- Bài 6.2 ----------
SQL_TONG_DM = """
SELECT danh_muc, SUM(so_luong) AS tong
FROM don_hang
GROUP BY danh_muc
"""

# ---------- Bài 6.3 ----------
SQL_SO_THU_TU = """
SELECT ma_don, danh_muc, so_luong,
       ROW_NUMBER() OVER (
           PARTITION BY danh_muc
           ORDER BY so_luong DESC, ma_don
       ) AS stt
FROM don_hang
ORDER BY danh_muc, stt
"""

SQL_NHAT_NHOM = """
WITH da_danh_so AS (
    SELECT ma_don, danh_muc, so_luong,
           ROW_NUMBER() OVER (
               PARTITION BY danh_muc
               ORDER BY so_luong DESC, ma_don
           ) AS stt
    FROM don_hang
)
SELECT ma_don, danh_muc, so_luong
FROM da_danh_so
WHERE stt = 1
ORDER BY danh_muc
"""

# Sáu đơn, ĐÃ XẾP so_luong từ lớn đến bé (mô phỏng)
DA_XEP = [
    {"ma_don": "D14", "danh_muc": "VPP", "so_luong": 20},
    {"ma_don": "D01", "danh_muc": "VPP", "so_luong": 10},
    {"ma_don": "D13", "danh_muc": "Thời trang", "so_luong": 4},
    {"ma_don": "D05", "danh_muc": "Thời trang", "so_luong": 3},
    {"ma_don": "D04", "danh_muc": "Điện tử", "so_luong": 2},
    {"ma_don": "D03", "danh_muc": "Điện tử", "so_luong": 1},
]


def danh_so(hang_da_xep, cot_nhom):
    """ROW_NUMBER: mỗi nhóm đếm riêng 1, 2, 3, ..."""
    dem = {}
    ket_qua = []
    for h in hang_da_xep:
        nhom = h[cot_nhom]
        dem[nhom] = dem.get(nhom, 0) + 1
        ket_qua.append([h["ma_don"], nhom, dem[nhom]])
    return ket_qua


if __name__ == "__main__":
    conn = tao_csdl()
    print(hoi(conn, SQL_DAU))
    print(hoi(conn, SQL_TONG_DM))
    print(hoi(conn, SQL_CUA_SO).head(4))
    print(hoi(conn, SQL_SO_THU_TU).head(6))
    print(hoi(conn, SQL_NHAT_NHOM))
    print(danh_so(DA_XEP, "danh_muc"))
