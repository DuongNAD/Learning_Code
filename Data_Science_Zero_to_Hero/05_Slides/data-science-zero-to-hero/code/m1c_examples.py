"""Ví dụ Bài 1.3, 1.4, 1.5: list, dict, if, for và hàm."""

# ----- Bài 1.3: mỗi bạn một biến -----
diem_lan = 7.5
diem_minh = 9.0
diem_hoa = 4.0
tong_diem = diem_lan + diem_minh + diem_hoa

# ----- Bài 1.3: list -----
diem = [7.5, 9.0, 4.0, 6.5, 8.0]
print(diem[0])
print(diem[2])
print(diem[-1])
print(diem[-2])

# Cắt lát: lấy một đoạn
print(diem[1:3])
print(diem[:2])
print(diem[3:])

# Sửa và thêm
gio_hang = ["sữa", "trứng", "gạo"]
gio_hang[1] = "bánh mì"
gio_hang.append("táo")
print(gio_hang)

# Bốn câu hỏi về một list số
print(len(diem))
print(sum(diem))
print(min(diem), max(diem))
print(sum(diem) / len(diem))

# ----- Bài 1.3: dict -----
sinh_vien = {"ten": "An", "lop": "DS01", "diem": 7.0}
print(sinh_vien["ten"])
sinh_vien["diem"] = 8.0
sinh_vien["tuoi"] = 20
print("lop" in sinh_vien)
print("sdt" in sinh_vien)
print(sinh_vien)

# Một bảng nhỏ: list các dict
bang = [
    {"ten": "An", "diem": 7.0},
    {"ten": "Bình", "diem": 9.0},
    {"ten": "Chi", "diem": 5.5},
]
print(bang[1])
print(bang[1]["diem"])
print(len(bang))

# ----- Bài 1.4: if -----
so_du = 20
gia = 35
if so_du >= gia:
    print("Mua được")
    so_du = so_du - gia
else:
    print("Chưa đủ tiền")
print("Còn", so_du)

km = 4
if km <= 2:
    phi = 0
elif km <= 5:
    phi = 15
else:
    phi = 30
print("Phí giao hàng:", phi)

# ----- Bài 1.4: for và range -----
don = [45, 120, 30, 80]
for tien in don:
    print("Đơn", tien)
for i in range(3):
    print(i)

# Mẫu cộng dồn
tong = 0
for tien in don:
    tong = tong + tien
print(tong)

# Mẫu đếm
mon = ["trà đào", "cà phê", "trà đào", "nước cam"]
so_ly = 0
for ten_mon in mon:
    if ten_mon == "trà đào":
        so_ly = so_ly + 1
print(so_ly)

# Mẫu lọc vào list mới
don_lon = []
for tien in don:
    if tien >= 50:
        don_lon.append(tien)
print(don_lon)


# ----- Bài 1.5: hàm -----
def tinh_tien(gia_mot_ly, so_ly=1):
    """Trả về số tiền phải trả (nghìn đồng)."""
    thanh_tien = gia_mot_ly * so_ly
    return thanh_tien


hoa_don = tinh_tien(30, 2)
print(hoa_don)
print(tinh_tien(25))


def in_tong(a, b):
    print(a + b)


def tra_tong(a, b):
    return a + b


x = in_tong(2, 3)
y = tra_tong(2, 3)
print(x)
print(y)


# ----- Bài 1.5a: định nghĩa và gọi hàm -----
def chao(ten):
    print("Chào", ten)


chao("An")
chao("Bình")


def bao_gia(mon_nuoc, gia_tien):
    print(f"{mon_nuoc}: {gia_tien} nghìn")


bao_gia("trà đào", 30)
bao_gia("cà phê", 25)
