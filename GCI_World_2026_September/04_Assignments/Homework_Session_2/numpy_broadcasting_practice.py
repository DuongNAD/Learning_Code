"""
GCI World 2026 - Thuc Hanh Quy Tac Lan Truyen Kich Thuoc (Broadcasting Rules)
=============================================================================

Muc tieu thuc hanh:
1. Nam vung co che Trailing Dimensions va bo khuyet chieu (prepend 1).
2. Chuan hoa Mean Centering bang keepdims=True tren truc axis=0.
3. Tinh toan ma tran khoang cach Euclidean (Pairwise Distance Matrix) 
   giua 2 tap diem ma KHONG su dung bat ky vong lap for nao.

Tai lieu ly thuyet doi chieu:
- GCI_World_2026_September/study_notes/03_NumPy_Computing.md (Muc 1.4 & 1.5)
"""

import numpy as np

# ---------------------------------------------------------------------------
# BAI TAP 1: Mean Centering (Chuan hoa tru trung binh cot)
# ---------------------------------------------------------------------------
def mean_center_columns(X: np.ndarray) -> np.ndarray:
    """
    Bai 1: Tru gia tri trung binh cua moi cot cho tat ca phan tu trong cot do.
    
    Dau vao:
        X: Ma tran 2D shape (N, D)
    Dau ra:
        X_centered: Ma tran shape (N, D) sao cho trung binh moi cot bang 0.
        
    Goi y Socratic:
        - Tinh trung binh doc theo cot dung axis=0.
        - De broadcasting tru truc tiep duoc ma tran (N, D) voi vector trung binh,
          shape cua vector trung binh nen la (1, D) thay vi (D,).
        - Tham so nao trong np.mean giup giu nguyen so chieu?
    """
    # TODO: Nguoi hoc dien code tai day
    raise NotImplementedError("Hay hoan thanh ham mean_center_columns")


# ---------------------------------------------------------------------------
# BAI TAP 2: Row-wise Scaling (Nhan trong so theo hang)
# ---------------------------------------------------------------------------
def scale_rows_by_weights(X: np.ndarray, weights: np.ndarray) -> np.ndarray:
    """
    Bai 2: Nhan tung hang i cua ma tran X voi gia tri vo huong weights[i].
    
    Dau vao:
        X: Ma tran 2D shape (N, D)
        weights: Mang 1D shape (N,) chua trong so cua tung hang.
    Dau ra:
        X_scaled: Ma tran shape (N, D)
        
    Goi y Socratic:
        - So sanh trailing dimensions: X co shape (N, D), weights co shape (N,).
        - Khi can le phai: D vs N -> Lỗi khong tuong thich!
        - Lam the nao de bien weights tu (N,) thanh (N, 1) bang np.newaxis hoac reshape?
    """
    # TODO: Nguoi hoc dien code tai day
    raise NotImplementedError("Hay hoan thanh ham scale_rows_by_weights")


# ---------------------------------------------------------------------------
# BAI TAP 3: Pairwise Euclidean Distance Matrix (Khong dung vong lap for)
# ---------------------------------------------------------------------------
def compute_pairwise_distances(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """
    Bai 3: Tinh ma tran khoang cach Euclidean giua tat ca cac cap diem giua A va B.
    
    Dau vao:
        A: Tap hop N diem trong khong gian D chieu, shape (N, D)
        B: Tap hop M diem trong khong gian D chieu, shape (M, D)
    Dau ra:
        D_matrix: Ma tran khoang cach shape (N, M), trong do:
                  D_matrix[i, j] = sqrt(sum_k (A[i, k] - B[j, k])^2)
                  
    Goi y Socratic (Chien thuat 3D Broadcasting):
        - A can duoc mo rong chieu thanh: (N, 1, D)
        - B can duoc mo rong chieu thanh: (1, M, D)
        - Phep tru (A[:, np.newaxis, :] - B[np.newaxis, :, :]) se tu dong
          broadcast thanh shape gi?
        - Tinh tong binh phuong hieu tren truc toa do khong gian nao? (axis=-1)
        - Cuoi cung su dung np.sqrt de lay can bac hai.
    """
    # TODO: Nguoi hoc dien code tai day
    raise NotImplementedError("Hay hoan thanh ham compute_pairwise_distances")


# ---------------------------------------------------------------------------
# TEST RUNNER & VERIFICATION SUITE
# ---------------------------------------------------------------------------
def run_verification_tests():
    print("=" * 65)
    print("BAT DAU KIEM THU QUY TAC BROADCASTING TRONG NUMPY")
    print("=" * 65)
    
    # 1. Test Bai 1
    print("\n[Kiem thu Bai 1: Mean Centering]")
    X1 = np.array([
        [10.0, 20.0, 30.0],
        [20.0, 40.0, 60.0],
        [30.0, 60.0, 90.0]
    ])
    try:
        X1_centered = mean_center_columns(X1)
        col_means = X1_centered.mean(axis=0)
        assert X1_centered.shape == (3, 3), f"Loi shape: {X1_centered.shape}"
        assert np.allclose(col_means, 0.0), f"Mean cot chua bang 0: {col_means}"
        print("  -> PASSED: Mean cua moi cot deu triet tieu ve 0.0 chinh xac.")
    except NotImplementedError:
        print("  -> PENDING: Ham mean_center_columns chua duoc cai dat.")
    except Exception as e:
        print(f"  -> FAILED: {e}")

    # 2. Test Bai 2
    print("\n[Kiem thu Bai 2: Row-wise Scaling]")
    X2 = np.array([
        [1.0, 2.0],
        [3.0, 4.0],
        [5.0, 6.0]
    ])
    w2 = np.array([2.0, 10.0, -1.0])
    expected_X2_scaled = np.array([
        [2.0, 4.0],
        [30.0, 40.0],
        [-5.0, -6.0]
    ])
    try:
        X2_scaled = scale_rows_by_weights(X2, w2)
        assert X2_scaled.shape == (3, 2), f"Loi shape: {X2_scaled.shape}"
        assert np.allclose(X2_scaled, expected_X2_scaled), "Ket qua scale khong dung ky vong"
        print("  -> PASSED: Tinh toan trong so tung hang khop voi ky vong.")
    except NotImplementedError:
        print("  -> PENDING: Ham scale_rows_by_weights chua duoc cai dat.")
    except Exception as e:
        print(f"  -> FAILED: {e}")

    # 3. Test Bai 3
    print("\n[Kiem thu Bai 3: Pairwise Euclidean Distance Matrix]")
    A3 = np.array([
        [0.0, 0.0],
        [3.0, 4.0]
    ])  # 2 diem
    B3 = np.array([
        [0.0, 0.0],
        [1.0, 0.0],
        [0.0, 4.0]
    ])  # 3 diem
    
    # Khoang cach giai tich mau:
    # A[0]=(0,0) toi B[0]=(0,0) -> 0.0
    # A[0]=(0,0) toi B[1]=(1,0) -> 1.0
    # A[0]=(0,0) toi B[2]=(0,4) -> 4.0
    # A[1]=(3,4) toi B[0]=(0,0) -> sqrt(3^2 + 4^2) = 5.0
    # A[1]=(3,4) toi B[1]=(1,0) -> sqrt((3-1)^2 + (4-0)^2) = sqrt(4 + 16) = sqrt(20) ~ 4.4721
    # A[1]=(3,4) toi B[2]=(0,4) -> sqrt((3-0)^2 + (4-4)^2) = 3.0
    expected_dist = np.array([
        [0.0, 1.0, 4.0],
        [5.0, np.sqrt(20.0), 3.0]
    ])
    try:
        D = compute_pairwise_distances(A3, B3)
        assert D.shape == (2, 3), f"Loi shape: {D.shape}, ky vong (2, 3)"
        assert np.allclose(D, expected_dist), "Ma tran khoang cach khong khop voi tinh toan giai tich"
        print("  -> PASSED: Ma tran khoang cach 2D broadcasting tinh toan hoan toan chinh xac!")
    except NotImplementedError:
        print("  -> PENDING: Ham compute_pairwise_distances chua duoc cai dat.")
    except Exception as e:
        print(f"  -> FAILED: {e}")

    print("\n" + "=" * 65)


if __name__ == "__main__":
    run_verification_tests()
