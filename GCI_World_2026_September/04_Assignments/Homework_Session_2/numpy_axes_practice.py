"""
GCI World 2026 - Thao tac theo truc khong gian (Axes in NumPy)

=== MUC TIEU THUC HANH ===
Hieu sau va lam chu tham so `axis=0` va `axis=1` tren mang 2 chieu.
Quy tac vang: `axis` la chieu bi tieu bien (nen lai) sau phep tinh.

Du lieu: Bang diem cua 3 hoc sinh tren 2 mon hoc [Toan, Ly]
shape = (3, 2): 3 hang (hoc sinh), 2 cot (mon hoc).
"""

import numpy as np

# Ma tran diem so: 3 hang (Hoc sinh A, B, C), 2 cot (Mon Toan, Mon Ly)
scores = np.array([
    [8.0, 9.0],  # Hoc sinh A: Toan 8.0, Ly 9.0
    [7.0, 6.0],  # Hoc sinh B: Toan 7.0, Ly 6.0
    [9.0, 9.0]   # Hoc sinh C: Toan 9.0, Ly 9.0
])

def calculate_student_average(scores_matrix):
    """
    Bai 1: Tinh diem trung binh cua TUNG HOC SINH.
    - Dau vao: scores_matrix co shape (3, 2)
    - Dau ra: mang 1D co shape (3,) gom [8.5, 6.5, 9.0]
    Goi y: Tinh trung binh theo chieu ngang (nen cac cot lai).
    """
    student_avg = np.mean(scores_matrix, axis=1)
    return student_avg

def find_subject_max(scores_matrix):
    """
    Bai 2: Tim diem cao nhat cua TUNG MON HOC.
    - Dau vao: scores_matrix co shape (3, 2)
    - Dau ra: mang 1D co shape (2,) gom [9.0, 9.0]
    Goi y: Tim gia tri lon nhat theo chieu doc (nen cac hang lai).
    """
    subject_max = np.max(scores_matrix, axis=0)
    return subject_max

def calculate_subject_sum(scores_matrix):
    """
    Bai 3: Tinh tong diem cua TUNG MON HOC cua ca lop.
    - Dau vao: scores_matrix co shape (3, 2)
    - Dau ra: mang 1D co shape (2,) gom [24.0, 24.0] (Toan: 8+7+9, Ly: 9+6+9)
    """
    subject_sum = np.sum(scores_matrix, axis=0)
    return subject_sum

def main():
    print("=== BANG DIEM SO GOC (Shape: 3x2) ===")
    print(scores)
    print("-" * 45)

    # --- Kiem tra Bai 1 ---
    std_avg = calculate_student_average(scores)
    expected_std_avg = np.array([8.5, 6.5, 9.0])
    print("\n[Bai 1] Diem trung binh tung hoc sinh:")
    print("Ket qua cua ban :", std_avg)
    print("Ket qua ky vong :", expected_std_avg)
    if std_avg is not None and np.allclose(std_avg, expected_std_avg):
        print("-> Ket qua: CHINH XAC (Pass)")
    else:
        print("-> Ket qua: CHUA DUNG (Fail)")

    # --- Kiem tra Bai 2 ---
    sbj_max = find_subject_max(scores)
    expected_sbj_max = np.array([9.0, 9.0])
    print("\n[Bai 2] Diem cao nhat tung mon:")
    print("Ket qua cua ban :", sbj_max)
    print("Ket qua ky vong :", expected_sbj_max)
    if sbj_max is not None and np.allclose(sbj_max, expected_sbj_max):
        print("-> Ket qua: CHINH XAC (Pass)")
    else:
        print("-> Ket qua: CHUA DUNG (Fail)")

    # --- Kiem tra Bai 3 ---
    sbj_sum = calculate_subject_sum(scores)
    expected_sbj_sum = np.array([24.0, 24.0])
    print("\n[Bai 3] Tong diem tung mon:")
    print("Ket qua cua ban :", sbj_sum)
    print("Ket qua ky vong :", expected_sbj_sum)
    if sbj_sum is not None and np.allclose(sbj_sum, expected_sbj_sum):
        print("-> Ket qua: CHINH XAC (Pass)")
    else:
        print("-> Ket qua: CHUA DUNG (Fail)")

if __name__ == '__main__':
    main()
