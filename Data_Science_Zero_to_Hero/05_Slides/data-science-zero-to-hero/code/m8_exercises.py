"""Bài tập Module 8: hồi quy và train/test.

Dữ liệu: data/nha_dat.csv (MÔ PHỎNG, giá: triệu đồng).
Làm cả 5 bài sau Bài 8.3b.
Bài tập 1, 2 chỉ dùng Python thuần.
Bài tập 3, 4, 5 cần scikit-learn (thiếu thì chạy trong thư mục
code: python -m pip install scikit-learn).
Code mẫu gần giống nằm trong m8_examples.py.
Chạy test: python -m pytest test_m8_exercises.py
Chạy riêng một bài: thêm -k bai1 (bai2, bai3...).
"""


def do_sai_so(gia_that, gia_doan):
    """Bài tập 1. Sai số của từng căn và MAE, tính tay.

    Trả về dict có 2 khóa:
      "sai_so": list độ lệch (đã bỏ dấu trừ) của từng vị trí
      "mae": trung bình của list đó

    >>> ket_qua = do_sai_so([10, 20, 30], [12, 17, 30])
    >>> ket_qua["sai_so"]
    [2, 3, 0]
    >>> round(ket_qua["mae"], 2)
    1.67
    """
    # TODO: list rỗng, vòng for, abs, append, rồi chia
    raise NotImplementedError


def chon_duong(cac_duong, ds_x, ds_y):
    """Bài tập 2. Trong nhiều đường, chọn đường có MAE nhỏ nhất.

    cac_duong: list các dict {"a": ..., "b": ...}
    Trả về dict {"a": ..., "b": ..., "mae": ...} của đường
    tốt nhất. Đường đoán: y = a * x + b.

    >>> duong = [{"a": 1, "b": 0}, {"a": 2, "b": 1}]
    >>> chon_duong(duong, [1, 2, 3], [3, 5, 7])
    {'a': 2, 'b': 1, 'mae': 0.0}
    """
    # TODO: giữ "đường tốt nhất" và "MAE nhỏ nhất" đến giờ
    raise NotImplementedError


def du_doan_mot_nha(bang, cot, gia_tri):
    """Bài tập 3. Cho máy học trên cả bảng, rồi đoán một căn.

    bang: DataFrame có cột "gia". cot: tên 1 cột đặc trưng.
    Trả về giá đoán (một số) khi cột đó bằng gia_tri.

    >>> import pandas as pd
    >>> b = pd.DataFrame({"m2": [1, 2, 3], "gia": [3, 5, 7]})
    >>> round(float(du_doan_mot_nha(b, "m2", 10)), 1)
    21.0
    """
    import pandas as pd
    from sklearn.linear_model import LinearRegression

    # TODO: X là bảng 2 lớp ngoặc; fit; predict trên một bảng
    # mới có đúng 1 hàng, cùng tên cột
    raise NotImplementedError


def loi_train_test(bang, cac_cot, seed):
    """Bài tập 4. MAE trên phần học và trên phần thi.

    cac_cot: list tên cột đặc trưng. Chia với test_size=0.25
    và random_state=seed. Mô hình: LinearRegression.
    Trả về dict {"train": ..., "test": ...}.

    Ví dụ: loi_train_test(bang_nha, ["dien_tich"], 0) cho
    hai số khoảng vài trăm (triệu đồng).
    """
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_absolute_error
    from sklearn.model_selection import train_test_split

    # TODO: chia, fit CHỈ trên train, predict 2 lần, đo 2 lần
    raise NotImplementedError


def so_voi_baseline(bang, cac_cot, seed):
    """Bài tập 5. Mô hình có hơn cách "luôn đoán trung bình"?

    Chia như Bài tập 4 (test_size=0.25, random_state=seed).
    Baseline: mọi căn trong test đều đoán bằng giá trung
    bình của TRAIN.
    Trả về dict {"baseline": MAE, "mo_hinh": MAE,
    "tot_hon": True nếu MAE mô hình nhỏ hơn}.

    Ví dụ: so_voi_baseline(bang_nha, ["dien_tich"], 0)
    cho "tot_hon": True.
    """
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_absolute_error
    from sklearn.model_selection import train_test_split

    # TODO: trung bình của y_train, không phải của y_test
    raise NotImplementedError


if __name__ == "__main__":
    from pathlib import Path

    import pandas as pd

    bang = pd.read_csv(Path(__file__).parent / "data" / "nha_dat.csv")
    for cot in [["dien_tich"], ["dien_tich", "cach_trung_tam"]]:
        print(cot, so_voi_baseline(bang, cot, 0))
