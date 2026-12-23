"""Bài tập Module 10: chống rò rỉ, Pipeline, ColumnTransformer.

Bài tập 1, 2, 3 làm sau Bài 10.1. Bài tập 4, 5 làm sau Bài 10.2.
Thay dòng raise NotImplementedError bằng code của bạn.
Chạy test: python -m pytest test_m10_exercises.py
"""
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def dien_theo_train(train, test):
    """Bài tập 1. Điền ô trống (None) bằng trung bình của train.

    Trung bình chỉ tính từ các số khác None trong train.
    Trả về hai list mới: train đã điền, test đã điền.
    Giả sử train có ít nhất một số khác None.

    Ví dụ: dien_theo_train([2, None, 4], [None, 100])
    trả về ([2, 3.0, 4], [3.0, 100])
    """
    # TODO: tính trung bình từ train trước, rồi mới điền
    raise NotImplementedError


def chuan_hoa_theo_train(train, test):
    """Bài tập 2. Chuẩn hóa train và test bằng thống kê của train.

    Mỗi số: (x - trung bình train) / độ lệch chuẩn train
    (độ lệch chuẩn chia cho n). Không có ô trống,
    train có ít nhất hai số khác nhau.
    Trả về hai list mới.

    Ví dụ: chuan_hoa_theo_train([2, 4], [6])
    trả về ([-1.0, 1.0], [3.0])
    """
    # TODO: test không được tham gia tính trung bình và độ lệch
    raise NotImplementedError


def tao_day_chuyen():
    """Bài tập 3. Tạo một Pipeline CHƯA fit gồm ba bước.

    Tên và việc của từng bước, đúng thứ tự:
      "dien"    : điền ô trống bằng trung bình (mean)
      "chuan"   : chuẩn hóa
      "mo_hinh" : LogisticRegression

    Ví dụ: day = tao_day_chuyen()
           day.fit(X_train, y_train)
           day.predict(X_test)
    """
    # TODO: Pipeline([...]) với ba cặp (tên, công cụ)
    raise NotImplementedError


def nhan_chua_gap(train, test):
    """Bài tập 4. Nhãn chữ nào có trong test mà train chưa có?

    Trả về list các nhãn đó, theo thứ tự xuất hiện trong test,
    mỗi nhãn chỉ một lần.

    Ví dụ: nhan_chua_gap(["A", "B"], ["B", "C", "A", "C"])
    trả về ["C"]
    """
    # TODO: duyệt test, dùng in để hỏi "đã có chưa"
    raise NotImplementedError


def tao_bo_hai_lan(cot_so, cot_chu):
    """Bài tập 5. Tạo ColumnTransformer CHƯA fit có hai làn.

    Làn "so": chuẩn hóa các cột trong list cot_so
    (dữ liệu không có ô trống, chỉ cần StandardScaler).
    Làn "chu": one-hot các cột trong list cot_chu,
    gặp nhãn lạ thì cho cả hàng 0 thay vì báo lỗi.

    Ví dụ: bo = tao_bo_hai_lan(["phi"], ["goi"])
           bo.fit_transform(bang)
    """
    # TODO: ColumnTransformer([...]) với hai bộ ba
    raise NotImplementedError
