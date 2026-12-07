"""Test Module 4. Chạy: python -m pytest test_m4_exercises.py"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # vẽ không cần mở cửa sổ

import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
import pytest  # noqa: E402

import m4_exercises as ex  # noqa: E402

DATA = Path(__file__).parent / "data"
TONG_DT = 381087  # tổng doanh thu cả năm, nghìn đồng


@pytest.fixture
def bang():
    df = pd.read_csv(DATA / "ban_hang.csv")
    df["doanh_thu"] = df["so_luong"] * df["don_gia"]
    return df


@pytest.fixture
def ax():
    fig, ax = plt.subplots()
    yield ax
    plt.close(fig)


def co_du_nhan(ax):
    """Tiêu đề và nhãn hai trục không được để trống."""
    assert ax.get_title(), "Thiếu tiêu đề"
    assert ax.get_xlabel(), "Thiếu nhãn trục x"
    assert ax.get_ylabel(), "Thiếu nhãn trục y"


def ten_tren_truc_x(ax):
    ax.figure.canvas.draw()
    return [t.get_text() for t in ax.get_xticklabels()]


def test_bai1_ve_so_luong(bang, ax):
    assert ex.ve_so_luong(bang, ax) is ax
    co_du_nhan(ax)
    cot = ax.patches
    assert len(cot) == 10, "Cần đúng 10 cột (bins=10)"
    tong = 0
    for c in cot:
        tong = tong + c.get_height()
    assert tong == 656, "Tổng chiều cao các cột phải bằng số đơn"
    assert "cái" in ax.get_xlabel()


def test_bai2_ve_dt_danh_muc(bang, ax):
    assert ex.ve_dt_danh_muc(bang, ax) is ax
    co_du_nhan(ax)
    cao = [c.get_height() for c in ax.patches]
    assert len(cao) == 6, "Cần một cột cho mỗi danh mục"
    assert cao == sorted(cao, reverse=True), "Cột chưa giảm dần"
    assert sum(cao) == pytest.approx(TONG_DT)
    assert ten_tren_truc_x(ax)[0] == "Điện tử"
    assert "nghìn đồng" in ax.get_ylabel()


def test_bai3_ve_dt_theo_thang(bang, ax):
    assert ex.ve_dt_theo_thang(bang, ax) is ax
    co_du_nhan(ax)
    assert len(ax.lines) == 1, "Cần đúng một đường"
    y = list(ax.lines[0].get_ydata())
    assert len(y) == 12, "Cần 12 điểm, mỗi tháng một điểm"
    assert sum(y) == pytest.approx(TONG_DT)
    assert y[0] == pytest.approx(27527), "Tháng 01 phải đứng đầu"
    assert y[-1] == pytest.approx(50937), "Tháng 12 phải đứng cuối"
    assert "nghìn đồng" in ax.get_ylabel()


def test_bai4_ve_khach(bang, ax):
    assert ex.ve_khach(bang, ax) is ax
    co_du_nhan(ax)
    assert len(ax.collections) == 1, "Cần đúng một lần ax.scatter"
    diem = ax.collections[0].get_offsets()
    assert len(diem) == 120, "Cần một điểm cho mỗi khách"
    assert diem[:, 0].sum() == 656, "Trục x: số đơn của mỗi khách"
    assert diem[:, 1].sum() == pytest.approx(TONG_DT), \
        "Trục y: tổng doanh thu của mỗi khách"


def test_bai5_ve_hop_dt(bang, ax):
    assert ex.ve_hop_dt(bang, ax) is ax
    co_du_nhan(ax)
    assert set(ten_tren_truc_x(ax)) == set(bang["danh_muc"].unique())
    assert len(ax.lines) >= 6 * 5, "Chưa thấy 6 hộp của boxplot"
    assert ax.get_ylim()[1] >= 2900, "Trục y phải là doanh_thu"
    assert "nghìn đồng" in ax.get_ylabel()
