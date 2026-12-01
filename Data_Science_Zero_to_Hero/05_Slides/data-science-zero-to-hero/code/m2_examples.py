"""Ví dụ Module 2: NumPy."""
import numpy as np

# 1. Từ list sang mảng
diem_list = [7.5, 9.0, 4.0, 6.5, 8.0]
diem = np.array(diem_list)

# 2. Mảng 2 chiều: 3 học sinh x 4 môn
bang = np.array([[7.0, 8.5, 6.0, 9.0],
                 [5.5, 6.0, 7.5, 8.0],
                 [9.0, 9.5, 8.0, 7.0]])


def cong_diem_vong_for(ds, them):
    """Cộng thêm điểm cho từng phần tử bằng for."""
    ket_qua = []
    for d in ds:
        ket_qua.append(d + them)
    return ket_qua


def cong_diem_numpy(mang, them):
    """Cùng việc đó, một dòng NumPy."""
    return mang + them


if __name__ == "__main__":
    print([1, 2] + [3, 4])
    print(np.array([1, 2]) + np.array([3, 4]))
    print(bang.ndim, bang.shape, bang.size, bang.dtype)
    print(diem[0], diem[1:3])
    print(diem[diem >= 8])
    print(diem.mean(), diem.max())
    print(bang.mean(axis=0))
    print(bang.mean(axis=1))
    print(cong_diem_numpy(diem, 0.5))
