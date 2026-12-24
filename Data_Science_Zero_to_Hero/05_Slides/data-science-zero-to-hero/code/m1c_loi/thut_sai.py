don = [45, 120, 30, 80]
so_don_lon = 0
for tien in don:
    if tien >= 50:
        print("Đơn lớn:", tien)
    so_don_lon = so_don_lon + 1
print(so_don_lon)
