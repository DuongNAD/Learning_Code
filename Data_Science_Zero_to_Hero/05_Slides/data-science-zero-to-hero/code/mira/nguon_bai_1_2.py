# Bài 1.2: đơn này có được giảm giá không?
so_ly = 3
tong = 25000 * so_ly
du_tien = tong >= 100000
nhieu_ly = so_ly >= 3
duoc_giam = du_tien or nhieu_ly
print(tong, du_tien, nhieu_ly, duoc_giam)
print(du_tien and nhieu_ly, not du_tien)
