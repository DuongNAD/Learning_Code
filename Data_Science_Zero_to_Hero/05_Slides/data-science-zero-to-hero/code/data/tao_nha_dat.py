"""Sinh dữ liệu nhà đất MÔ PHỎNG cho Module 7 và Module 8.

Không phải giá nhà thật. Hai file:
- nha_dat_tho.csv: bản thô, có lỗi cố ý để luyện làm sạch (Module 7)
- nha_dat.csv: bản sạch, dùng để học mô hình hồi quy (Module 8)

Đơn vị: dien_tich m2, cach_trung_tam km, gia triệu đồng.
Chạy lại ra đúng file cũ vì seed cố định:

    python tao_nha_dat.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 2026
SO_NHA = 400
QUAN = ["Quận A", "Quận B", "Quận C", "Quận D"]
CONG_QUAN = {"Quận A": 900, "Quận B": 450, "Quận C": 150, "Quận D": 0}


def tao_sach(seed=SEED):
    """Giá = nền + diện tích + phòng ngủ + quận - xa trung tâm + nhiễu."""
    rng = np.random.default_rng(seed)
    quan = rng.choice(QUAN, SO_NHA, p=[0.2, 0.3, 0.3, 0.2])
    dien_tich = np.clip(rng.normal(75, 22, SO_NHA), 28, 160).round(0)
    phong = np.clip((dien_tich / 28 + rng.normal(0, 0.6, SO_NHA)).round(),
                    1, 6).astype(int)
    cach = np.clip(rng.gamma(4, 2, SO_NHA), 0.5, 25).round(1)
    tuoi = rng.integers(0, 31, SO_NHA)
    gia = (400 + 32 * dien_tich + 60 * phong
           + np.array([CONG_QUAN[q] for q in quan])
           - 45 * cach - 12 * tuoi + rng.normal(0, 260, SO_NHA))
    return pd.DataFrame({
        "ma_nha": [f"N{i:03d}" for i in range(1, SO_NHA + 1)],
        "quan": quan,
        "dien_tich": dien_tich.astype(int),
        "phong_ngu": phong,
        "cach_trung_tam": cach,
        "tuoi_nha": tuoi,
        "gia": np.clip(gia, 300, None).round(0).astype(int),
    })


def lam_ban(sach, seed=SEED + 1):
    """Thêm các lỗi hay gặp ngoài đời vào bản sạch."""
    rng = np.random.default_rng(seed)
    tho = sach.copy()
    tho["dien_tich"] = tho["dien_tich"].astype(float)
    tho["tuoi_nha"] = tho["tuoi_nha"].astype(float)
    # Ô trống
    tho.loc[rng.choice(SO_NHA, 28, replace=False), "dien_tich"] = np.nan
    tho.loc[rng.choice(SO_NHA, 45, replace=False), "tuoi_nha"] = np.nan
    # Gõ thừa số 0: diện tích gấp 10
    con = tho.index[tho["dien_tich"].notna()].to_numpy()
    sai = rng.choice(con, 4, replace=False)
    tho.loc[sai, "dien_tich"] = tho.loc[sai, "dien_tich"] * 10
    # Tên quận viết không thống nhất
    kieu = {"Quận A": "quận a", "Quận B": " Quận B", "Quận C": "QUẬN C"}
    for i in rng.choice(SO_NHA, 40, replace=False):
        cu = tho.loc[i, "quan"]
        tho.loc[i, "quan"] = kieu.get(cu, cu)
    # Giá là chữ, có dấu chấm ngăn nghìn và đơn vị: "2.850 triệu"
    tho["gia"] = tho["gia"].map(
        lambda g: f"{g:,}".replace(",", ".") + " triệu")
    # Hàng bị nhập trùng
    lap = tho.iloc[rng.choice(SO_NHA, 12, replace=False)]
    tho = pd.concat([tho, lap], ignore_index=True)
    return tho.sample(frac=1, random_state=SEED).reset_index(drop=True)


if __name__ == "__main__":
    noi_luu = Path(__file__).parent
    sach = tao_sach()
    tho = lam_ban(sach)
    sach.to_csv(noi_luu / "nha_dat.csv", index=False)
    tho.to_csv(noi_luu / "nha_dat_tho.csv", index=False)
    print("nha_dat.csv", sach.shape, "nha_dat_tho.csv", tho.shape)
