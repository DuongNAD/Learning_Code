"""Bài 1.3: dò từng dòng cách list và dict thay đổi."""
gia = [30, 25]
gia.append(35)
gia[0] = 32
tong = sum(gia)
mon = {"ten": "trà sữa", "gia": 32}
mon["gia"] = 35
mon["size"] = "L"
print(gia, tong)
print(mon)
