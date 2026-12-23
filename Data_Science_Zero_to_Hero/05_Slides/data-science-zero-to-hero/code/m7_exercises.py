"""Bài tập Module 7: khám dữ liệu, làm sạch, tương quan.

Mỗi bài dùng một bảng nhỏ khác bảng nhà đất trong slide.
Thay dòng raise NotImplementedError bằng code của bạn.
Chạy test: python -m pytest test_m7_exercises.py
Chỉ chạy bài 1: thêm  -k bai1  vào cuối lệnh.
"""
import pandas as pd


def dem_van_de(df):
    """Bài tập 1 (Bài 7.1). Khám một bảng bất kỳ.

    Trả về dict có 3 khóa:
    "hang": số hàng, "trung": số hàng trùng,
    "trong": tổng số ô trống của cả bảng.

    >>> df = pd.DataFrame({"a": [1, 1], "b": [None, None]})
    >>> dem_van_de(df)
    {'hang': 2, 'trung': 1, 'trong': 2}
    """
    # TODO: ba phép kiểm trong danh sách của Bài 7.1
    raise NotImplementedError


def doi_luong(cot):
    """Bài tập 2 (Bài 7.2). Cột lương viết bằng chữ.

    Nhận một Series chữ, trả về Series số nguyên.

    >>> doi_luong(pd.Series([" 12.500.000 đ"])).tolist()
    [12500000]
    """
    # TODO: thử từng bước trên một giá trị trước
    raise NotImplementedError


def sua_so_lon(bang, cot, nguong):
    """Bài tập 3 (Bài 7.2). Số quá lớn: sửa hay bỏ?

    Xét từng ô của cột `cot`:
    - lớn hơn nguong, chia 10 xong thì không còn lớn hơn nguong:
      coi là gõ thừa một số 0, thay bằng số đã chia 10
    - chia 10 xong mà vẫn lớn hơn nguong: không đoán được số
      đúng, đổi thành ô trống (gán None)
    - còn lại, kể cả ô đang trống: giữ nguyên
    Trả về bảng MỚI, bảng gốc giữ nguyên.

    >>> b = pd.DataFrame({"can_nang": [52.0, 610.0, 9000.0]})
    >>> sua_so_lon(b, "can_nang", 200)["can_nang"].tolist()
    [52.0, 61.0, nan]
    """
    # TODO: copy, viết ra điều kiện cho từng trường hợp, rồi loc
    raise NotImplementedError


def lam_sach_quan(df):
    """Bài tập 4 (Bài 7.2). Sổ bán hàng của quán trà sữa.

    Cột mon (chữ), so_ly (số, có ô trống) và gia (chữ). Giá được
    ghi hai kiểu: "25.000 đ" hoặc "25k", cả hai đều là 25000;
    chữ k có thể viết hoa, hai đầu có thể thừa khoảng trắng.

    Trả về bảng MỚI, làm theo đúng thứ tự:
    - mon: bỏ khoảng trắng hai đầu, viết thường
    - gia: số nguyên
    - bỏ hàng trùng (sau khi đã sửa chữ)
    - so_ly trống: điền 1 (quán chỉ ghi số ly khi khách mua
      từ 2 ly trở lên, nên đây không phải chỗ điền trung vị)
    - thêm cột thanh_tien = gia nhân so_ly

    >>> df = pd.DataFrame(
    ...     {"mon": [" Trà đào"], "gia": ["25K"], "so_ly": [2.0]})
    >>> lam_sach_quan(df)["thanh_tien"].tolist()
    [50000.0]
    """
    # TODO: thử đổi "25k" trên một chuỗi trước, rồi mới làm cả cột
    raise NotImplementedError


def cot_lien_he_nhat(df, dich):
    """Bài tập 5 (Bài 7.3). Cột nào đi cùng cột đích nhất?

    Trong các cột số khác cột `dich`, trả về TÊN cột có
    hệ số tương quan với `dich` xa số 0 nhất (kể cả âm).

    >>> df = pd.DataFrame({"y": [1, 2, 3], "a": [3, 2, 1],
    ...                    "b": [1, 3, 2]})
    >>> cot_lien_he_nhat(df, "y")
    'a'
    """
    # TODO: df.corr(numeric_only=True), abs(), vòng for
    raise NotImplementedError
