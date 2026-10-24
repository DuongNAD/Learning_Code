"""
GCI World 2026 - Benchmark Template

=== LÝ THUYẾT (Theory) ===
- NumPy ndarray sử dụng bộ nhớ C-contiguous (liền kề) và thực thi tính toán bằng tập lệnh SIMD (Single Instruction, Multiple Data) giúp tăng tốc độ xử lý số học lên từ 50-100 lần so với vòng lặp `for` trên Python list thông thường.
- Vectorized operations (Tính toán véc-tơ hóa) cho phép áp dụng phép toán trên toàn bộ mảng thay vì duyệt từng phần tử.

[Socratic Scaffold]
- Nếu kích thước ma trận là 1000x1000 (1 triệu phần tử), bạn dự đoán NumPy sẽ nhanh hơn Python thuần bao nhiêu lần?
- Nếu hàm NumPy báo lỗi "operands could not be broadcast together", bạn cần kiểm tra lại quy tắc gì?

=== THỰC HÀNH (Practice) ===
Mục tiêu: Ôn tập và thực hành tối ưu hóa xử lý dữ liệu bằng mảng nhiều chiều của NumPy.
Yêu cầu:
1. Viết script tính toán tổng các phần tử của hai ma trận hoặc nhân ma trận.
2. Viết hai phiên bản:
   a) Sử dụng vòng lặp `for` thuần túy của Python.
   b) Sử dụng Vectorized Operations của NumPy.
3. Đo thời gian chạy của cả hai phiên bản và so sánh kết quả.
4. KHÔNG sử dụng vòng lặp `for` cho hàm xử lý bằng NumPy.
"""

import numpy as np
import time

def compute_with_for_loop(matrix_a, matrix_b):
    """
    Thực hiện phép tính cộng phần tử tương ứng của hai ma trận bằng vòng lặp Python.
    (Học viên hoàn thành logic tại đây)
    """
    rows = len(matrix_a)
    cols = len(matrix_a[0])

    result = []

    for i in range(rows):
        new_row = []
        for j in range(cols):
            val = matrix_a[i][j] + matrix_b[i][j]
            new_row.append(val)
        result.append(new_row)
    
    return result

def compute_with_numpy(matrix_a, matrix_b):
    
    return matrix_a + matrix_b

def main():
    # Khởi tạo kích thước ma trận
    # Cảnh báo: Với vòng lặp for, đừng để size quá lớn lúc mới test (ví dụ test trước với 500)
    size = 1000 
    
    print(f"--- Đang chuẩn bị dữ liệu: Ma trận {size}x{size} ---")
    
    # Sử dụng NumPy để sinh dữ liệu mảng, sau đó chuyển đổi thành List thuần túy của Python 
    # để đo đạc cho công bằng.
    np_matrix_a = np.random.rand(size, size)
    np_matrix_b = np.random.rand(size, size)
    
    list_matrix_a = np_matrix_a.tolist()
    list_matrix_b = np_matrix_b.tolist()

    # --- 1. Đo lường tốc độ Python For Loop ---
    print("\nChạy tính toán bằng Python For Loop...")
    start_time_for_1 = time.time()
    result1 = compute_with_for_loop(list_matrix_a, list_matrix_b)
    time_for_1 = time.time() - start_time_for_1
    print(f"Thời gian For Loop: {time_for_1:.4f} giây")

    # TODO 5: Lấy thời gian kết thúc và tính toán thời gian chạy
    # time_for = ...
    # print(f"Thời gian For Loop: {time_for:.4f} giây")


    # --- 2. Đo lường tốc độ NumPy Vectorization ---
    print("\nChạy tính toán bằng NumPy Vectorization...")
    start_time_for_2 = time.time()
    result2 = compute_with_numpy(np_matrix_a,np_matrix_b)
    time_for_2 = time.time() - start_time_for_2
    print(f"Thời gian For NumPy: {time_for_2:.4f} giây")

    
    # --- 3. Kiểm tra tính đúng đắn & Kết luận ---
    # TODO 7: Sử dụng np.allclose() để kiểm tra xem result_for và result_np có khớp nhau không
    is_correct = np.allclose(result1, result2)
    print(f"\nKết quả tính toán khớp nhau: {is_correct}")

    # TODO 8: In ra tỷ lệ so sánh giữa For Loop và NumPy (Gấp bao nhiêu lần?)
    print(f"NumPy nhanh gấp {time_for_1 / time_for_2:.2f} lần!")

if __name__ == "__main__":
    main()
