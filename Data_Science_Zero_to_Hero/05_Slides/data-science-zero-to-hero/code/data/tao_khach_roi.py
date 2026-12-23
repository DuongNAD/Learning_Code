"""Sinh file khach_roi.csv: khách thuê bao MÔ PHỎNG, dùng cho Module 9 và 10.

Không phải khách thật. Cột roi_bo: 1 là khách đã hủy, 0 là khách còn ở lại.
Cột ngay_huy chỉ có giá trị khi khách đã hủy: đây là cột RÒ RỈ cố ý
để luyện ở Module 10. phi_thang: nghìn đồng.
Chạy lại ra đúng file cũ vì seed cố định:

    python tao_khach_roi.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 77
SO_KHACH = 1000


def tao_bang(seed=SEED):
    rng = np.random.default_rng(seed)
    hop_dong = rng.choice(["Theo tháng", "Một năm", "Hai năm"], SO_KHACH,
                          p=[0.55, 0.28, 0.17])
    so_thang = np.clip(rng.gamma(2.0, 11, SO_KHACH), 1, 72).round().astype(int)
    phi = np.clip(rng.normal(180, 55, SO_KHACH), 60, 350).round(0)
    goi_ho_tro = rng.poisson(1.3, SO_KHACH)
    tuoi = np.clip(rng.normal(38, 12, SO_KHACH), 18, 75).round(0)
    cong_hd = {"Theo tháng": 1.7, "Một năm": -0.6, "Hai năm": -1.8}
    diem = (-2.3 + np.array([cong_hd[h] for h in hop_dong])
            - 0.06 * so_thang + 0.009 * (phi - 180) + 0.95 * goi_ho_tro)
    xac_suat = 1 / (1 + np.exp(-diem))
    roi_bo = (rng.random(SO_KHACH) < xac_suat).astype(int)
    ngay = pd.Timestamp("2026-01-01") + pd.to_timedelta(
        rng.integers(0, 90, SO_KHACH), unit="D")
    bang = pd.DataFrame({
        "ma_kh": [f"T{i:04d}" for i in range(1, SO_KHACH + 1)],
        "tuoi": tuoi, "hop_dong": hop_dong, "so_thang": so_thang,
        "phi_thang": phi, "so_goi_ho_tro": goi_ho_tro,
        "ngay_huy": np.where(roi_bo == 1, ngay.strftime("%Y-%m-%d"), None),
        "roi_bo": roi_bo,
    })
    bang.loc[rng.choice(SO_KHACH, 60, replace=False), "tuoi"] = np.nan
    bang.loc[rng.choice(SO_KHACH, 40, replace=False), "phi_thang"] = np.nan
    return bang


if __name__ == "__main__":
    bang = tao_bang()
    noi_luu = Path(__file__).parent / "khach_roi.csv"
    bang.to_csv(noi_luu, index=False)
    print(noi_luu.name, bang.shape, "ti le roi bo", bang["roi_bo"].mean())
