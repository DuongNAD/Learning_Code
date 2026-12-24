"""Bài 1.4: cộng dồn, đếm và lọc trong một vòng for."""
don = [45, 120, 30, 80]
tong = 0
so_don_lon = 0
don_lon = []
for tien in don:
    tong = tong + tien
    if tien >= 50:
        so_don_lon = so_don_lon + 1
        don_lon.append(tien)
print(tong, so_don_lon, don_lon)
