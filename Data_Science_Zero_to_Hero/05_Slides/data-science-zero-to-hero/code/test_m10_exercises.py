"""Test Module 10. Chạy: python -m pytest test_m10_exercises.py"""
import numpy as np
import pandas as pd
import pytest
from sklearn.pipeline import Pipeline

import m10_exercises as ex


def test_bai1_dien_dung_so():
    train, test = [10, None, 20, 30], [None, 1000]
    a, b = ex.dien_theo_train(train, test)
    assert a == pytest.approx([10, 20, 20, 30]), "xem lại trung bình train"
    assert b == pytest.approx([20, 1000]), "test phải dùng số của train"


def test_bai1_khong_sua_list_goc():
    train, test = [1, None], [None]
    ex.dien_theo_train(train, test)
    assert train == [1, None] and test == [None], "hãy tạo list mới"


def test_bai2_chuan_hoa():
    a, b = ex.chuan_hoa_theo_train([1, 3, 5, 7], [4, 100])
    do_lech = 5 ** 0.5
    assert a == pytest.approx([(x - 4) / do_lech for x in [1, 3, 5, 7]])
    assert b == pytest.approx([0, 96 / do_lech]), "test dùng số của train"


def test_bai3_ba_buoc():
    day = ex.tao_day_chuyen()
    assert isinstance(day, Pipeline), "cần trả về một Pipeline"
    assert [ten for ten, _ in day.steps] == ["dien", "chuan", "mo_hinh"]


def test_bai3_hoc_tu_train():
    X = pd.DataFrame({"a": [1.0, 2.0, np.nan, 9.0]})
    day = ex.tao_day_chuyen()
    day.fit(X, [0, 0, 1, 1])
    assert day.named_steps["dien"].statistics_[0] == pytest.approx(4.0), \
        "bước điền phải dùng trung bình"
    assert day.named_steps["chuan"].mean_[0] == pytest.approx(4.0)
    assert list(day.predict(X.iloc[[0, 3]])) == [0, 1]


def test_bai4_nhan_la():
    assert ex.nhan_chua_gap(["x", "y"], ["z", "y", "w", "z"]) == ["z", "w"]


def test_bai4_khong_co_nhan_la():
    assert ex.nhan_chua_gap(["x", "y"], ["y", "x"]) == []


def test_bai5_hai_lan():
    bang = pd.DataFrame({"phi": [10.0, 30.0], "goi": ["A", "B"]})
    bo = ex.tao_bo_hai_lan(["phi"], ["goi"])
    ra = bo.fit_transform(bang)
    assert np.allclose(ra, [[-1, 1, 0], [1, 0, 1]]), "xem lại hai làn"
    assert [t[0] for t in bo.transformers] == ["so", "chu"]


def test_bai5_nhan_la():
    bang = pd.DataFrame({"phi": [10.0, 30.0], "goi": ["A", "B"]})
    bo = ex.tao_bo_hai_lan(["phi"], ["goi"])
    bo.fit(bang)
    ra = bo.transform(pd.DataFrame({"phi": [20.0], "goi": ["C"]}))
    assert np.allclose(ra, [[0, 0, 0]]), "nhãn lạ phải thành toàn 0"
