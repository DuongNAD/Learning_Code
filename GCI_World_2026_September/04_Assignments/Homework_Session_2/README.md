# Tóm Tắt & Danh Mục Thực Hành Session 2: Điện Toán Mảng Hiệu Năng Cao Với NumPy

Chương trình: Global Consumer Intelligence (GCI World 2026 September) · Matsuo-Iwasawa Lab · Đại học Tokyo  
Tên bài tập: **Homework 1: Efficient Data Manipulation Using Numpy**  
Hạn chót (Deadline): **Thứ Năm, 08/10/2026 (11:00 UTC / 18:00 Giờ Việt Nam)**  
Trạng thái: **Đã hoàn thành & Nộp bài thành công (3.0 / 3.0 điểm)**  
Thư mục: `04_Assignments/Homework_Session_2/`

---

## 1. Cấu Trúc Thư Mục Session 2

```text
Homework_Session_2/
├── README.md                       # Bản tóm tắt tiếng Việt & danh mục file thực hành
├── notebooks/                      # Sổ tay Jupyter thực hành & nộp bài
│   └── HW1 for Session2.ipynb      # Sổ tay bài tập tuần gốc từ Omnicampus
├── main.py                         # Triển khai hàm lọc mảng HW1 (bội số của 5 và số lẻ)
├── numpy_axes_practice.py          # Bài tập thực hành chiều ma trận (axis=0 vs axis=1, keepdims)
├── numpy_benchmark_template.py     # Đo lường hiệu năng vector hóa NumPy vs vòng lặp thuần Python
├── numpy_broadcasting_practice.py  # Thực hành cơ chế lan truyền kích thước & khoảng cách Euclidean
└── test.py                         # File kịch bản kiểm thử nhanh
```

---

## 2. Tóm Tắt Bài Tập Tuần (HW1)

- **Đề bài:** Viết hàm nhận đầu vào là mảng 1 chiều chứa các số nguyên `a`, trả về mảng con chứa các phần tử đồng thời thỏa mãn:
  1. Là bội số của 5 (`a % 5 == 0`)
  2. Là số lẻ (`a % 2 != 0`)
- **Triển khai chuẩn vector hóa:**
  ```python
  def homework(a):
      condition_mask = (a % 5 == 0) & (a % 2 != 0)
      return a[condition_mask]
  ```
- **Kết quả:** Đã nộp lên hệ thống Autograder của OmniCampus và đạt điểm tuyệt đối 3.0/3.0.

---

## 3. Các Bài Thực Hành Mở Rộng Kèm Theo

1. [`numpy_benchmark_template.py`](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_2/numpy_benchmark_template.py):
   - Đo đạc tốc độ xử lý vector hóa với SIMD AVX-512 so với vòng lặp `for` thông thường (NumPy nhanh hơn từ 50x đến 200x).
2. [`numpy_axes_practice.py`](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_2/numpy_axes_practice.py):
   - Làm chủ cơ chế collapsing theo chiều: `axis=0` (thu gọn theo hàng, tính theo từng cột) vs `axis=1` (thu gọn theo cột, tính theo từng hàng).
   - Bảo toàn số chiều với `keepdims=True`.
3. [`numpy_broadcasting_practice.py`](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_2/numpy_broadcasting_practice.py):
   - Khử vòng lặp bằng luật căn chỉnh chiều sau (Trailing Dimensions Alignment).
   - Tính toán ma trận khoảng cách Euclidean đa chiều (Pairwise Distance Matrix).
