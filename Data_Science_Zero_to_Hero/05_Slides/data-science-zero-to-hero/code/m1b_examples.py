# Bài 1.1: biến và số
gia_ly = 30000
so_ly = 2
thanh_tien = gia_ly * so_ly
print(thanh_tien)

so_ly = so_ly + 1
print(so_ly, thanh_tien)
thanh_tien = gia_ly * so_ly
print(thanh_tien)

# Bài 1.1: các phép tính
print(7 / 2, 7 // 2, 7 % 2)
print(2 ** 3)
print(10 + 2 * 3, (10 + 2) * 3)

# Bài 1.1: int và float
giam = 0.1
tien_giam = thanh_tien * giam
print(tien_giam)
print(type(gia_ly), type(giam), type(tien_giam))

# Bài 1.2: chuỗi
ten_mon = "Trà đào"
loi_nhan = "Món: " + ten_mon
print(loi_nhan)
print(len(ten_mon), ten_mon[0], ten_mon[4])

# Bài 1.2: f-string và đổi kiểu
so_ly = 2
print(f"{so_ly} ly {ten_mon}")
trung_binh = 80000 / 3
print(f"Trung bình một đơn: {trung_binh:.1f} đồng")
chu = "2"
print(int(chu) + 2, chu + str(2), float("7.5"))

# Bài 1.2: đơn này có được giảm giá không?
so_ly = 3
tong = 25000 * so_ly
du_tien = tong >= 100000
nhieu_ly = so_ly >= 3
duoc_giam = du_tien or nhieu_ly
print(tong, du_tien, nhieu_ly, duoc_giam)
print(du_tien and nhieu_ly, not du_tien)
