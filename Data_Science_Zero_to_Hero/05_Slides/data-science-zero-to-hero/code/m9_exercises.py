"""Bài tập Module 9: phân loại và đánh giá.

Trong mọi bài, 1 nghĩa là "rời đi" (lớp cần tìm), 0 là "ở lại".
Hàm mẫu gần giống nằm trong m9_examples.py.
Chạy test một bài:  python -m pytest test_m9_exercises.py -k bai1
"""


def bai1_vi_tri_sai(that, doan):
    """Bài 1. Tìm VỊ TRÍ (đếm từ 0) của các khách bị đoán sai.

    Trả về dict có 2 khóa: "bo_sot" và "bao_nham",
    mỗi khóa là một list vị trí, từ nhỏ đến lớn.

    >>> bai1_vi_tri_sai([1, 0, 1, 0], [0, 0, 1, 1])
    {'bo_sot': [0], 'bao_nham': [3]}
    """
    # TODO: một vòng for theo vị trí i, hai list rỗng
    raise NotImplementedError


def bai2_ba_diem(bao_dung, bao_nham, bo_sot):
    """Bài 2. Từ ba ô đã đếm, tính precision, recall, F1.

    Trả về dict có 3 khóa: "precision", "recall", "f1".
    Nếu một phép chia có mẫu số bằng 0 thì điểm đó là 0.

    >>> bai2_ba_diem(3, 1, 3)
    {'precision': 0.75, 'recall': 0.5, 'f1': 0.6}
    >>> bai2_ba_diem(0, 0, 0)
    {'precision': 0, 'recall': 0, 'f1': 0}
    """
    # TODO: kiểm tra mẫu số trước khi chia
    raise NotImplementedError


def bai3_so_nguoi_bi_bao(xac_suat, cac_nguong):
    """Bài 3. Với mỗi ngưỡng, đếm số khách bị báo "rời đi"
    (xác suất lớn hơn hoặc bằng ngưỡng).

    Trả về dict: khóa là ngưỡng, giá trị là số khách.

    >>> bai3_so_nguoi_bi_bao([0.9, 0.4, 0.1], [0.3, 0.5])
    {0.3: 2, 0.5: 1}
    """
    # TODO: vòng for ngoài đi qua ngưỡng, vòng trong đếm
    raise NotImplementedError


def bai4_nguong_re_nhat(bang, gia_bao_nham, gia_bo_sot):
    """Bài 4. Chọn ngưỡng có tổng chi phí nhỏ nhất.

    bang là list các dict, mỗi dict có khóa
    "nguong", "bao_nham", "bo_sot".
    Chi phí = bao_nham * gia_bao_nham + bo_sot * gia_bo_sot.
    Nếu hai ngưỡng bằng chi phí, lấy ngưỡng đứng trước.

    >>> bang = [{"nguong": 0.3, "bao_nham": 8, "bo_sot": 1},
    ...         {"nguong": 0.6, "bao_nham": 2, "bo_sot": 5}]
    >>> bai4_nguong_re_nhat(bang, 1, 3)
    0.3
    """
    # TODO: nhớ chi phí nhỏ nhất đã gặp và ngưỡng của nó
    raise NotImplementedError


def bai5_tom_tat_diem(diem):
    """Bài 5. Tóm tắt điểm của các lượt cross-validation.

    diem là list số (mỗi lượt một điểm).
    Trả về dict có 2 khóa:
    "trung_binh": trung bình các điểm,
    "khoang": điểm cao nhất trừ điểm thấp nhất.

    >>> kq = bai5_tom_tat_diem([0.5, 0.7, 0.6])
    >>> round(kq["trung_binh"], 2), round(kq["khoang"], 2)
    (0.6, 0.2)
    """
    # TODO: sum, len, max, min
    raise NotImplementedError
