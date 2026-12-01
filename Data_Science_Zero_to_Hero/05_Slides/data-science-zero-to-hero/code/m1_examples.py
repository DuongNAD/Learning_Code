"""Ví dụ Module 1: Python căn bản cho Data Science."""

# 1. Biến và kiểu dữ liệu
ten = "An"          # str: chuỗi
tuoi = 20           # int: số nguyên
chieu_cao = 1.68    # float: số thực
dang_hoc = True     # bool: đúng / sai

# 2. List: nhiều giá trị theo thứ tự
diem = [7.5, 9.0, 4.0, 6.5, 8.0]

# 3. Dict: tra cứu theo khóa
sinh_vien = {"ten": "An", "lop": "DS01", "diem_tb": 7.0}


def xep_loai(d):
    """Trả về xếp loại bằng chữ cho một điểm số."""
    if d >= 8:
        return "Giỏi"
    elif d >= 6.5:
        return "Khá"
    elif d >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def thong_ke_diem(ds_diem):
    """Đếm số điểm đạt (từ 5 trở lên) và tính trung bình."""
    tong = 0
    so_dat = 0
    for d in ds_diem:
        tong = tong + d
        if d >= 5:
            so_dat = so_dat + 1
    trung_binh = tong / len(ds_diem)
    return so_dat, trung_binh


def dem_xep_loai(ds_diem):
    """Đếm mỗi xếp loại xuất hiện bao nhiêu lần."""
    dem = {}
    for d in ds_diem:
        loai = xep_loai(d)
        dem[loai] = dem.get(loai, 0) + 1
    return dem


if __name__ == "__main__":
    print(type(ten), type(tuoi), type(chieu_cao))
    print(7 / 2, 7 // 2)
    print("data" + "science", "data"[0])
    print(list(range(3)), list(range(1, 5)))
    print(sinh_vien["lop"])
    print(thong_ke_diem(diem))
    print(dem_xep_loai(diem))
