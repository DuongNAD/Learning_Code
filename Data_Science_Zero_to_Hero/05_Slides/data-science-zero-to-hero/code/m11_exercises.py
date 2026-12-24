"""Bài tập Module 11: k-means và phân cụm khách hàng.

Bài tập 1, 2, 3 làm sau Bài 11.1. Bài tập 4, 5 làm sau Bài 11.2.
Chỉ cần Python thường. Thay raise NotImplementedError bằng code.
Chạy test: python -m pytest test_m11_exercises.py
"""


def diem_xa_tam_nhat(diem, tam):
    """Bài tập 1. Điểm nào xa tâm nhất?

    diem là list các điểm [x, y], tam là một điểm [x, y].
    Trả về CHỈ SỐ (tính từ 0) của điểm xa tam nhất.
    Giả sử chỉ có một điểm xa nhất.

    Ví dụ: diem_xa_tam_nhat([[1, 1], [4, 5], [2, 2]], [1, 1])
    trả về 1
    """
    # TODO: tính khoảng cách từng điểm, nhớ chỉ số lớn nhất
    raise NotImplementedError


def tinh_inertia(diem, nhan, tam):
    """Bài tập 2. Tính inertia.

    nhan[i] là số thứ tự cụm của diem[i]; tam[c] là tâm cụm c.
    Inertia: cộng bình phương khoảng cách từ mỗi điểm tới
    tâm của cụm chứa nó. Không lấy căn.

    Ví dụ: tinh_inertia([[0, 0], [2, 0], [5, 5]],
                        [0, 0, 1], [[1, 0], [5, 5]])
    trả về 2
    """
    # TODO: mỗi điểm dùng đúng tâm của nó
    raise NotImplementedError


def dem_theo_cum(nhan):
    """Bài tập 3. Đếm số điểm trong mỗi cụm.

    Trả về dict: số cụm -> số điểm.

    Ví dụ: dem_theo_cum([0, 1, 0, 2, 0]) trả về {0: 3, 1: 1, 2: 1}
    """
    # TODO: mẫu đếm bằng dict với .get
    raise NotImplementedError


def khach_can_goi_lai(khach, so_ngay_toi_thieu, tien_toi_thieu):
    """Bài tập 4. Khách đáng gọi lại: lâu chưa mua mà từng chi nhiều.

    khach là list các dict có khóa "ma_kh", "so_ngay", "tong_tien".
    Chọn khách có so_ngay từ so_ngay_toi_thieu trở lên VÀ
    tong_tien từ tien_toi_thieu trở lên.
    Trả về list mã khách, giữ thứ tự ban đầu.

    Ví dụ: khach_can_goi_lai(
        [{"ma_kh": "A", "so_ngay": 90, "tong_tien": 500},
         {"ma_kh": "B", "so_ngay": 5, "tong_tien": 900}], 60, 300)
    trả về ["A"]
    """
    # TODO: mẫu lọc vào list mới, hai điều kiện
    raise NotImplementedError


def chon_so_cum(cac_inertia, ti_le):
    """Bài tập 5. Tìm chỗ gãy khuỷu bằng một quy tắc đơn giản.

    cac_inertia[0] là inertia khi có 1 cụm, cac_inertia[1] khi
    có 2 cụm, và cứ thế. Đi từ 1 cụm: nếu thêm một cụm nữa mà
    inertia giảm ít hơn ti_le (so với inertia hiện tại) thì dừng
    và trả về số cụm hiện tại. Không lần nào giảm ít thì trả về
    số cụm lớn nhất.

    Ví dụ: chon_so_cum([100, 40, 35, 33], 0.2) trả về 2
    (từ 2 sang 3 cụm chỉ giảm 5 / 40 = 0.125)
    """
    # TODO: số cụm = chỉ số trong list cộng 1
    raise NotImplementedError
