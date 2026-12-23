"""Test Module 9. Chạy: python -m pytest test_m9_exercises.py"""
import pytest

import m9_exercises as ex


def test_bai1_vi_tri_sai():
    that = [0, 1, 0, 0, 1, 1, 0]
    doan = [1, 0, 0, 1, 1, 0, 0]
    assert ex.bai1_vi_tri_sai(that, doan) == {
        "bo_sot": [1, 5], "bao_nham": [0, 3]}
    assert ex.bai1_vi_tri_sai([1, 0], [1, 0]) == {
        "bo_sot": [], "bao_nham": []}
    assert ex.bai1_vi_tri_sai([], []) == {
        "bo_sot": [], "bao_nham": []}


def test_bai2_ba_diem():
    kq = ex.bai2_ba_diem(6, 2, 4)
    assert kq["precision"] == pytest.approx(0.75)
    assert kq["recall"] == pytest.approx(0.6)
    assert kq["f1"] == pytest.approx(2 / 3)
    assert ex.bai2_ba_diem(0, 0, 5) == {
        "precision": 0, "recall": 0, "f1": 0}
    assert ex.bai2_ba_diem(0, 3, 0) == {
        "precision": 0, "recall": 0, "f1": 0}


def test_bai3_so_nguoi_bi_bao():
    p = [0.05, 0.2, 0.2, 0.55, 0.8]
    assert ex.bai3_so_nguoi_bi_bao(p, [0.2, 0.5, 0.9]) == {
        0.2: 4, 0.5: 2, 0.9: 0}
    assert ex.bai3_so_nguoi_bi_bao([], [0.5]) == {0.5: 0}


def test_bai4_nguong_re_nhat():
    bang = [{"nguong": 0.2, "bao_nham": 9, "bo_sot": 1},
            {"nguong": 0.5, "bao_nham": 3, "bo_sot": 3},
            {"nguong": 0.8, "bao_nham": 0, "bo_sot": 7}]
    assert ex.bai4_nguong_re_nhat(bang, 1, 10) == 0.2
    assert ex.bai4_nguong_re_nhat(bang, 1, 2) == 0.5
    assert ex.bai4_nguong_re_nhat(bang, 10, 1) == 0.8
    # bằng chi phí: lấy ngưỡng đứng trước
    assert ex.bai4_nguong_re_nhat(bang, 1, 3) == 0.2


def test_bai5_tom_tat_diem():
    kq = ex.bai5_tom_tat_diem([0.2, 0.4, 0.3, 0.7])
    assert kq["trung_binh"] == pytest.approx(0.4)
    assert kq["khoang"] == pytest.approx(0.5)
    kq = ex.bai5_tom_tat_diem([0.9])
    assert kq["trung_binh"] == pytest.approx(0.9)
    assert kq["khoang"] == 0
