"""Test Module 7. Chạy: python -m pytest test_m7_exercises.py"""
import pandas as pd

import m7_exercises as ex


def test_bai1_dem_du_ba_so():
    df = pd.DataFrame({
        "ten": ["An", "Bình", "An", "Chi", "An"],
        "diem": [8.0, None, 8.0, None, 8.0],
        "lop": ["A", "B", "A", None, "A"],
    })
    kq = ex.dem_van_de(df)
    mong = {"hang": 5, "trung": 2, "trong": 3}
    assert kq == mong, f"Cần {mong}, bạn trả về {kq}"


def test_bai2_doi_luong():
    cot = pd.Series(["12.500.000 đ", " 7.000.000 đ ", "900.000 đ"])
    kq = ex.doi_luong(cot)
    assert kq.tolist() == [12500000, 7000000, 900000]
    assert kq.dtype.kind == "i", "Cần kiểu số nguyên (astype)"
    assert cot[1] == " 7.000.000 đ ", "Đừng sửa Series gốc"


def test_bai3_sua_so_lon():
    bang = pd.DataFrame({
        "ten": ["An", "Bo", "Chi", "Dũng", "Giang", "Hà"],
        "can_nang": [48.0, 520.0, None, 610.0, 5200.0, 2000.0],
    })
    kq = ex.sua_so_lon(bang, "can_nang", 200)
    assert kq["can_nang"].fillna(-1).tolist() == [48, 52, -1, 61, -1, 200]
    assert bang["can_nang"][1] == 520.0, "Bảng gốc bị sửa"
    assert kq["ten"].tolist() == bang["ten"].tolist()


def bang_quan():
    return pd.DataFrame({
        "mon": ["Trà đào", " trà đào", "Trà sữa", "TRÀ SỮA ",
                "Hồng trà", "Trà vải"],
        "gia": ["25.000 đ", " 25k", "30.000 đ", "30K ",
                "20k", "28.000 đ"],
        "so_ly": [2.0, 2.0, 1.0, None, None, 7.0],
    })


def test_bai4_lam_sach_quan():
    tho = bang_quan()
    kq = ex.lam_sach_quan(tho)
    assert kq["mon"].tolist() == [
        "trà đào", "trà sữa", "trà sữa", "hồng trà", "trà vải"]
    assert kq["gia"].tolist() == [25000, 30000, 30000, 20000, 28000]
    assert kq["so_ly"].tolist() == [2.0, 1.0, 1.0, 1.0, 7.0]
    assert kq["thanh_tien"].tolist() == [
        50000, 30000, 30000, 20000, 196000]
    assert tho.equals(bang_quan()), "Bảng gốc bị sửa"


def test_bai5_cot_lien_he_nhat():
    df = pd.DataFrame({
        "ten": ["a", "b", "c", "d", "e"],
        "tuoi_xe": [1, 2, 4, 6, 9],
        "gia": [30, 27, 21, 15, 7],
        "so_cua": [4, 2, 4, 2, 4],
        "cong_suat": [100, 90, 95, 80, 85],
    })
    assert ex.cot_lien_he_nhat(df, "gia") == "tuoi_xe"
    assert ex.cot_lien_he_nhat(df, "tuoi_xe") == "gia"
