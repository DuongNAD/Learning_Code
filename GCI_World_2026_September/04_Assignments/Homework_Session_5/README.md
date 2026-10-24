# Tóm Tắt Nhiệm Vụ Bài Tập Session 5 (HW4): Hồi Quy Tuyến Tính Đơn (Simple Linear Regression) & Hệ Số Xác Định $R^2$

Chương trình: Global Consumer Intelligence (GCI World 2026 September) · Matsuo-Iwasawa Lab · Đại học Tokyo  
Tên bài tập: **Homework 4: Supervised Learning**  
Hạn chót (Deadline): **Thứ Sáu, 30/10/2026 (11:00 UTC / 18:00 Giờ Việt Nam)**  
Thư mục làm việc: [04_Assignments/Homework_Session_5/](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_5)  
Học liệu tham khảo: [lec5_slides.pdf](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/03_Materials/05_Supervised_Learning/lec5_slides.pdf), [lec5-1_notebook.ipynb](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/03_Materials/05_Supervised_Learning/lec5-1_notebook.ipynb), [lec5-2_notebook.ipynb](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/03_Materials/05_Supervised_Learning/lec5-2_notebook.ipynb)

---

## 1. Đề Bài & Mục Tiêu Nghiệp Vụ

Sử dụng tập dữ liệu **MyAnimeList** (`data/anime.csv`) đã qua bước tiền xử lý cơ bản, nhiệm vụ của bạn là xây dựng mô hình **Hồi quy tuyến tính đơn (Simple Linear Regression)** với:
- Biến giải thích (explanatory variable / feature) là cột có tên `X_column`.
- Biến mục tiêu (target variable) là cột có tên `Y_column`.

Sau khi huấn luyện mô hình trên tập dữ liệu được truyền vào, tính và trả về **Hệ số xác định (Coefficient of determination — $R^2$)** dưới dạng một số thực `float`.

> **Yêu cầu quan trọng từ đề bài:** Không biến đổi biến (log, scaling, chuẩn hóa) và không tiền xử lý thêm dữ liệu bên trong hàm; sử dụng trực tiếp dữ liệu từ `anime_data_extracted` như được truyền vào.

---

## 2. Đặc Tả Input / Output (API Signature)

```python
homework(anime_data_extracted: pd.DataFrame, X_column: str, Y_column: str) -> float
```

| Tham số | Kiểu dữ liệu | Ý nghĩa |
| :--- | :--- | :--- |
| `anime_data_extracted` | `pd.DataFrame` | Bảng dữ liệu anime đã qua tiền xử lý ở Mục 1 của notebook. |
| `X_column` | `str` | Tên cột biến giải thích (ví dụ: `'Members'`). |
| `Y_column` | `str` | Tên cột biến mục tiêu (ví dụ: `'Completed'`). |
| **Giá trị trả về (`result`)** | `float` | Hệ số xác định $R^2$ (`float`) của mô hình hồi quy tuyến tính đơn trên cặp biến `(X_column, Y_column)`. |

### Ví dụ đầu ra mẫu:
```python
result = homework(anime_data_extracted, X_column='Members', Y_column='Completed')
print(result)
# 0.954XXXXXXXXXXXX
```

---

## 3. Quy Trình Dữ Liệu & Tiền Xử Lý (Preparation)

Dữ liệu thô `anime.csv` đã được đặt sẵn tại `data/anime.csv`. Môi trường chấm tự động nạp sẵn các thư viện và thực thi quy trình chuẩn bị sau trước khi gọi `homework()`:

```python
import numpy as np
import pandas as pd
from sklearn import linear_model

anime_data = pd.read_csv('data/anime.csv')
anime_data_extracted = anime_data[anime_data['Score'] != 'Unknown'].copy()
anime_data_extracted['Score'] = pd.to_numeric(anime_data_extracted['Score'])
```

> **Lưu ý cốt tử:** Không đặt câu lệnh `import`, tải file hay đọc CSV vào bên trong thân hàm `homework()`.

---

## 4. Bộ Kiểm Thử Mẫu (Test Cases)

### Test Case 1: Toàn bộ tập dữ liệu (`X_column="Members"`, `Y_column="Completed"`)
- Lời gọi: `homework(anime_data_extracted, X_column="Members", Y_column="Completed")`
- Kỳ vọng: Trả về một số thực `float` xấp xỉ `0.954...` nằm trong khoảng $[0.0, 1.0]$.

### Test Case 2: Quan hệ tuyến tính hoàn hảo ($Y = 2X$)
```python
case_2_data = pd.DataFrame({
    "X": [1, 2, 3, 4],
    "Y": [2, 4, 6, 8],
})
case_2_answer = homework(case_2_data, X_column="X", Y_column="Y")
```
- **Đầu ra kỳ vọng:** `1.0`

### Test Case 3: Quan hệ tuyến tính không hoàn hảo
```python
case_3_data = pd.DataFrame({
    "X": [1, 2, 3, 4],
    "Y": [1, 2, 1, 2],
})
case_3_answer = homework(case_3_data, X_column="X", Y_column="Y")
```
- **Đầu ra kỳ vọng:** Xấp xỉ `0.2`

---

## 5. Các Bẫy Kỹ Thuật Thường Gặp (Common Pitfalls)

1. **Bẫy chiều dữ liệu đầu vào `X` trong scikit-learn (1D Series vs 2D DataFrame/ndarray):**
   Các bộ ước lượng của `scikit-learn` (`linear_model.LinearRegression()`) yêu cầu ma trận đặc trưng `X` phải là mảng **2 chiều** `(n_samples, n_features)`. Nếu bạn truyền `anime_data_extracted[X_column]` (1 chiều, shape `(n,)`), `fit()` sẽ báo lỗi `ValueError: Expected 2D array, got 1D array instead`. Hãy trích xuất `X` dưới dạng 2 chiều (ví dụ `anime_data_extracted[[X_column]]` hoặc `.values.reshape(-1, 1)`).
2. **Bẫy chia `train_test_split` khi đề không yêu cầu:**
   Đề bài yêu cầu tính hệ số xác định $R^2$ trực tiếp trên tập dữ liệu được truyền vào (`use the data as-is`), tức là cả `fit` và `score` đều thực hiện trên `(X, Y)` được trích từ `anime_data_extracted`. Nếu bạn tự ý `train_test_split`, kết quả trên Test Case 2 và Test Case 3 (chỉ có 4 mẫu) hoặc số chữ số thập phân sẽ lệch với đáp án của Autograder.
3. **Bẫy kiểu dữ liệu trả về (`np.float64` vs `float`):**
   Đảm bảo giá trị trả về tương thích kiểu `float` (ví dụ ép `float(result)` nếu cần).
4. **Không đưa `import` vào trong hàm `homework()`:**
   Module `linear_model` từ `sklearn` đã được import sẵn ở cell Preparation (`from sklearn import linear_model`).

---

## 6. Gợi Ý Tư Duy Socratic (DeepTutor Scaffolding)

- **Level 1 (Quan sát đầu vào/đầu ra):** Hàm `linear_model.LinearRegression()` cần những gì khi gọi `.fit(X, y)` và `.score(X, y)`? Shape của `X` và `y` khác nhau như thế nào?
- **Level 2 (Bất biến toán học):** Hệ số xác định $R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ đo lường tỷ lệ phương sai của $Y$ được giải thích bởi đường hồi quy tuyến tính theo $X$. Phương thức nào của đối tượng `LinearRegression` đã huấn luyện sẽ trả về trực tiếp giá trị $R^2$ này?

---

## 7. Tiêu Chuẩn Hoàn Thành (Definition of Done - DoD)

- [ ] Hoàn thiện hàm `homework(anime_data_extracted, X_column, Y_column)` trong [main.py](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_5/main.py) và notebook [HW4 for Session5.ipynb](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_5/notebooks/HW4%20for%20Session5.ipynb).
- [ ] Chạy `python main.py` vượt qua cả 3 Test Cases (`Test Case 1 ~ 0.954`, `Test Case 2 == 1.0`, `Test Case 3 ~ 0.2`).
- [ ] Nộp hàm `homework()` lên Omnicampus trước hạn **30/10/2026 18:00** và đạt **3.0 / 3.0 điểm**.
