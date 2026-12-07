"""Sinh file ban_hang.csv: dữ liệu bán hàng MÔ PHỎNG của cả năm 2025.

Không phải số liệu thật. Dùng cho Module 4 trở đi khi cần nhiều
hàng hơn don_hang.csv (16 đơn). Đơn giá tính bằng nghìn đồng.
Chạy lại luôn ra đúng file cũ vì seed cố định:

    python tao_ban_hang.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 2025

# Danh mục -> {sản phẩm: đơn giá (nghìn đồng)}
SAN_PHAM = {
    "Điện tử": {"Tai nghe": 350, "Chuột máy tính": 220, "Sạc dự phòng": 480,
                "Bàn phím": 650, "Loa bluetooth": 890},
    "Thời trang": {"Áo thun": 150, "Áo khoác": 520, "Mũ lưỡi trai": 90,
                   "Quần jean": 450},
    "Gia dụng": {"Bình nước": 120, "Đèn bàn": 280, "Nồi chiên": 1450},
    "Văn phòng phẩm": {"Bút bi": 5, "Vở 200 trang": 18, "Bút dạ quang": 12,
                       "Sổ tay": 35},
    "Sách": {"Sách kỹ năng": 95, "Truyện tranh": 30},
    "Thể thao": {"Dây nhảy": 60, "Bóng đá": 250, "Thảm yoga": 320},
}
TI_LE_DANH_MUC = {"Điện tử": 0.22, "Thời trang": 0.20, "Gia dụng": 0.12,
                  "Văn phòng phẩm": 0.22, "Sách": 0.14, "Thể thao": 0.10}
# Số đơn mỗi tháng: ít vào tháng 2 (Tết), nhiều vào tháng 11-12 (mùa sale)
SO_DON_THANG = [50, 34, 45, 46, 48, 50, 52, 58, 60, 55, 76, 82]
SO_KHACH = 120


def so_luong_ngau_nhien(rng, gia):
    """Hàng rẻ mua nhiều cái một lúc, hàng đắt thường chỉ 1-2 cái."""
    if gia < 50:
        return int(rng.integers(2, 25))
    if gia < 300:
        return int(rng.integers(1, 6))
    return int(rng.integers(1, 3))


def tao_bang(seed=SEED):
    rng = np.random.default_rng(seed)
    danh_muc = list(TI_LE_DANH_MUC)
    hang = []
    for thang, so_don in enumerate(SO_DON_THANG, start=1):
        so_ngay = pd.Period(f"2025-{thang:02d}").days_in_month
        for _ in range(so_don):
            dm = rng.choice(danh_muc, p=list(TI_LE_DANH_MUC.values()))
            sp = rng.choice(list(SAN_PHAM[dm]))
            gia = SAN_PHAM[dm][sp]
            ngay = f"2025-{thang:02d}-{int(rng.integers(1, so_ngay + 1)):02d}"
            ma_kh = f"K{int(rng.integers(1, SO_KHACH + 1)):03d}"
            hang.append([ngay, ma_kh, sp, dm, so_luong_ngau_nhien(rng, gia), gia])
    bang = pd.DataFrame(hang, columns=["ngay", "ma_kh", "san_pham", "danh_muc",
                                       "so_luong", "don_gia"])
    bang = bang.sort_values(["ngay", "ma_kh"], kind="stable").reset_index(drop=True)
    bang.insert(0, "ma_don", [f"D{i:04d}" for i in range(1, len(bang) + 1)])
    return bang


if __name__ == "__main__":
    bang = tao_bang()
    noi_luu = Path(__file__).parent / "ban_hang.csv"
    bang.to_csv(noi_luu, index=False)
    print(noi_luu.name, bang.shape)
