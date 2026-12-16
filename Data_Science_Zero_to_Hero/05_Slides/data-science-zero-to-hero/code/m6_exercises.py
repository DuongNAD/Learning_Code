"""Bài tập Module 6: viết lại các câu hỏi pandas bằng SQL.

Dữ liệu: bảng don_hang và khach_hang (từ Module 3, mô phỏng;
đơn giá: nghìn đồng), nạp vào SQLite bằng tao_csdl() trong
m6_examples.py. Mỗi hàm trả về MỘT câu SQL (một chuỗi).
Test chạy câu SQL của bạn rồi so với kết quả pandas.
Chạy test: python -m pytest test_m6_exercises.py
Chạy thử, xem bảng kết quả: python m6_exercises.py
"""
from m6_examples import hoi, tao_csdl


def bai1_sql():
    """Bài 1. Các đơn của danh mục 'Điện tử'.
    Cột: ma_don, san_pham, so_luong. Xếp theo ma_don tăng dần.
    (Module 3, bài 2: loc_danh_muc)
    """
    # TODO: SELECT ... FROM don_hang WHERE ... ORDER BY ...
    raise NotImplementedError


def bai2_sql():
    """Bài 2. Đơn nào thiếu so_luong HOẶC thiếu don_gia?
    Cột: ma_don. Xếp theo ma_don.
    (Module 3, bài 3: tìm ô trống)
    """
    # TODO: nhớ cách hỏi một ô có phải NULL không
    raise NotImplementedError


def bai3_sql():
    """Bài 3. Tổng doanh thu mỗi danh mục, lớn nhất trước.
    Cột: danh_muc, doanh_thu (= tổng so_luong * don_gia).
    (Module 3, bài 1 và bài 4)
    """
    # TODO: biểu thức trong SUM(...), AS, GROUP BY, ORDER BY
    raise NotImplementedError


def bai4_sql():
    """Bài 4. Khách nào có tổng doanh thu từ 500 nghìn trở lên?
    Cột: ma_kh, doanh_thu. Lớn nhất trước.
    """
    # TODO: điều kiện trên tổng của nhóm, không trên từng hàng
    raise NotImplementedError


def bai5_sql():
    """Bài 5. Tổng doanh thu mỗi thành phố, lớn nhất trước.
    Chỉ tính đơn có khách nằm trong bảng khach_hang.
    Cột: thanh_pho, doanh_thu.
    (Module 3, bài 5: dt_theo_thanh_pho)
    """
    # TODO: JOIN hai bảng trước, rồi mới GROUP BY
    raise NotImplementedError


if __name__ == "__main__":
    conn = tao_csdl()
    for bai in [bai1_sql, bai2_sql, bai3_sql, bai4_sql, bai5_sql]:
        print(f"\n=== {bai.__name__} ===")
        try:
            print(hoi(conn, bai()))
        except NotImplementedError:
            print("chưa làm")
