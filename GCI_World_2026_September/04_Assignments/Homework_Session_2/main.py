import numpy as np

def homework(a):
    """
    Bài tập: Lọc mảng
    - Đầu vào: mảng 1 chiều chứa các số nguyên `a`.
    - Đầu ra: mảng 1D chỉ chứa các phần tử thỏa mãn:
      1. Là bội số của 5
      2. Là số lẻ
    """
    condition_mask = (a % 5 == 0) & (a % 2 != 0)
    result = a[condition_mask]
    return result

if __name__ == '__main__':
    a = np.array([1, 5, 10, 3, 4, 25, 30])
    print("Input:", a)
    print("Output:", homework(a))
