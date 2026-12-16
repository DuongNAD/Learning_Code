import numpy as np

diem_list = [1, 4, 5, 7, 12, 36, 99]

diem_list.sort()

diem = np.array(diem_list)
min_max_scaler = (diem - diem[0])/(diem[diem.size - 1] - diem[0])
np.set_printoptions(precision=2, suppress=False)
print(min_max_scaler)

# 2. Mảng 2 chiều: 3 học sinh x 4 môn
# bang = np.array([[7.0, 8.5, 6.0, 9.0],
#                  [5.5, 6.0, 7.5, 8.0],
#                  [9.0, 9.5, 8.0, 7.0]])
# print(bang.sum(axis=1))

# listA = [[1,2],[3,4]]
# listB = [3,4,5]
# print(listA + listB)
# print(bang.dtype)
#
#
# print(diem + 1)
# print(diem.dtype)
# import pandas as pd
# df = pd.read_csv("file.csv")
# print(df.groupby("ma_kh")["ma_don"].count())
#
# def so_don_theo_khach(bang):
#     """Mỗi khách đặt bao nhiêu đơn, nhiều nhất trước."""
#     dem = bang.groupby("ma_kh")["ma_don"].count()
#     return dem.sort_values(ascending=False)
#
# print(so_don_theo_khach(df).head(3))

