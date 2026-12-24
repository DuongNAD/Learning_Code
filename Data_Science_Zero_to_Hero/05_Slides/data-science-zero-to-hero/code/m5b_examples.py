"""Ví dụ Bài 5.2: vì sao mẫu nhỏ trông hẹp hơn tổng thể.

Tổng thể chỉ có 4 số nên đếm hết được mọi mẫu 2 số.
Chạy: python m5b_examples.py
"""


def hai_cach_chia(tong_the):
    """Trung bình phương sai của mọi mẫu 2 số (rút có trả
    lại), theo hai cách chia: cho n và cho n - 1."""
    chia_n = []
    chia_n_1 = []
    for a in tong_the:
        for b in tong_the:
            tb = (a + b) / 2
            tong = (a - tb) ** 2 + (b - tb) ** 2
            chia_n.append(tong / 2)
            chia_n_1.append(tong / 1)
    so_mau = len(chia_n)
    return sum(chia_n) / so_mau, sum(chia_n_1) / so_mau


if __name__ == "__main__":
    print(hai_cach_chia([2, 4, 6, 8]))
