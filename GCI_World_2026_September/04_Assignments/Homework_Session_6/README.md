# Tóm Tắt Nhiệm Vụ Bài Tập Session 6 (HW5): Đánh Giá Mô Hình Với Pipeline & Cross-Validation

Chương trình: Global Consumer Intelligence (GCI World 2026 September) · Matsuo-Iwasawa Lab · Đại học Tokyo  
Tên bài tập: **Homework 5: Model Evaluation**  
Hạn chót (Deadline): **Thứ Năm, 05/11/2026 (11:00 UTC / 18:00 Giờ Việt Nam)**  
Thư mục làm việc: [04_Assignments/Homework_Session_6/](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_6)  
Học liệu tham khảo: [lec6_slides.pdf](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/03_Materials/06_Model_Evaluation/lec6_slides.pdf), [lec6_notebook.ipynb](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/03_Materials/06_Model_Evaluation/lec6_notebook.ipynb)

---

## 1. Đề Bài & Mục Tiêu Nghiệp Vụ

Sử dụng tập dữ liệu **Breast Cancer Wisconsin** đã được chia sẵn tập huấn luyện `(X_train, y_train)` ở Mục 1 của notebook, nhiệm vụ của bạn là:
1. Lựa chọn bộ phân loại (classifier) tương ứng với tham số `model_type`:
   - `'logistic_regression'` -> `LogisticRegression()`
   - `'decision_tree'` -> `DecisionTreeClassifier()`
   - `'svm'` -> `SVC()`
2. Đóng gói một `Pipeline` gồm hai bước theo thứ tự: chuẩn hóa đặc trưng bằng `StandardScaler()` và mô hình phân loại đã chọn.
3. Đánh giá `Pipeline` bằng kiểm định chéo $k$-fold (`cross_val_score(..., cv=k)`) trên tập huấn luyện `(X_train, y_train)`.
4. Tính và trả về **độ chính xác trung bình (mean accuracy)** qua $k$ folds dưới dạng một số thực `float`.

---

## 2. Đặc Tả Input / Output (API Signature)

```python
homework(X_train: pd.DataFrame, y_train: pd.Series, model_type: str, k: int) -> float
```

| Tham số | Kiểu dữ liệu | Ý nghĩa |
| :--- | :--- | :--- |
| `X_train` | `pd.DataFrame` | Ma trận đặc trưng tập huấn luyện (455 dòng × 30 cột). |
| `y_train` | `pd.Series` | Nhãn mục tiêu tập huấn luyện (`0` hoặc `1`). |
| `model_type` | `str` | Tên mô hình: `'logistic_regression'`, `'decision_tree'`, hoặc `'svm'`. |
| `k` | `int` | Số lượng fold dùng trong kiểm định chéo (`cv=k`). |
| **Giá trị trả về (`mean_score`)** | `float` | Độ chính xác trung bình (mean cross-validation accuracy) kiểu `float`. |

### Ví dụ đầu ra mẫu:
```python
result = homework(X_train, y_train, 'logistic_regression', 5)
print(result)
# 0.9802XXXXXXXXXXXX
```

---

## 3. Quy Trình Dữ Liệu & Tiền Xử Lý (Preparation)

Môi trường chấm tự động nạp sẵn các lớp từ `scikit-learn` và chia tập dữ liệu trước khi gọi `homework()`:

```python
import numpy as np
import pandas as pd

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC

data = load_breast_cancer(as_frame=True)
X = data.frame.drop(columns=['target'])
y = data.frame['target']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```

> **Lưu ý cốt tử:** Không đặt câu lệnh `import` hoặc mã tải/chia dữ liệu bên trong thân hàm `homework()`.

---

## 4. Bộ Kiểm Thử Mẫu (Test Cases)

### Test Case 1: Logistic Regression (`k=5`)
- Lời gọi: `homework(X_train, y_train, model_type="logistic_regression", k=5)`
- Kỳ vọng: Trả về `float` xấp xỉ `0.9802...` nằm trong khoảng $[0.0, 1.0]$.

### Test Case 2: Decision Tree (`k=3`)
- Lời gọi: `homework(X_train, y_train, model_type="decision_tree", k=3)`
- Kỳ vọng: Trả về độ chính xác trung bình qua 3 folds trong khoảng $[0.0, 1.0]$.

### Test Case 3: Support Vector Machine (`k=5`)
- Lời gọi: `homework(X_train, y_train, model_type="svm", k=5)`
- Kỳ vọng: Trả về độ chính xác trung bình qua 5 folds trong khoảng $[0.0, 1.0]$.

---

## 5. Các Bẫy Kỹ Thuật Thường Gặp (Common Pitfalls)

1. **Bẫy rò rỉ dữ liệu (Data Leakage) khi chuẩn hóa ngoài `Pipeline`:**
   Nếu bạn gọi `StandardScaler().fit_transform(X_train)` trước rồi mới truyền vào `cross_val_score(model, X_scaled, y_train, cv=k)`, thống kê trung bình và độ lệch chuẩn của validation fold sẽ bị rò rỉ vào quá trình biến đổi. Đề bài yêu cầu bắt buộc gói `StandardScaler()` và classifier vào trong `Pipeline([...])` rồi truyền toàn bộ pipeline vào `cross_val_score` để mỗi fold tự `fit` bộ scaler riêng.
2. **Bẫy truyền thêm tham số không được yêu cầu vào các bộ phân loại:**
   Giữ nguyên các tham số mặc định khi khởi tạo `LogisticRegression()`, `DecisionTreeClassifier()`, và `SVC()` trừ khi đề bài chỉ định khác, để kết quả khớp chính xác với bộ chấm Omnicampus.
3. **Bẫy kiểu dữ liệu trả về:**
   `cross_val_score(...)` trả về một mảng NumPy gồm $k$ điểm số. Bạn cần lấy giá trị trung bình (`.mean()`) và ép kiểu về `float` thuần của Python (`float(scores.mean())`).

---

## 6. Gợi Ý Tư Duy Socratic (DeepTutor Scaffolding)

- **Level 1 (Cấu trúc Pipeline):** Đối tượng `Pipeline(steps=[...])` nhận danh sách các tuple `('ten_buoc', doi_tuong)`. Khi `cross_val_score(pipeline, X_train, y_train, cv=k)` chạy ở fold thứ $i$, phương thức nào của `StandardScaler` được gọi trên $k-1$ folds huấn luyện và phương thức nào được gọi trên fold kiểm định?
- **Level 2 (Luồng rẽ nhánh):** Với 3 giá trị hợp lệ của `model_type` (`'logistic_regression'`, `'decision_tree'`, `'svm'`), bạn có thể dùng cấu trúc ánh xạ `dict` hoặc `if/elif` như thế nào để code gọn và tránh lỗi chính tả?

---

## 7. Tiêu Chuẩn Hoàn Thành (Definition of Done - DoD)

- [ ] Hoàn thiện hàm `homework(X_train, y_train, model_type, k)` trong [main.py](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_6/main.py) và notebook [HW5 for Session6.ipynb](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_6/notebooks/HW5%20for%20Session6.ipynb).
- [ ] Chạy `python main.py` vượt qua cả 3 Test Cases (`logistic_regression` đạt `~0.9802`).
- [ ] Nộp hàm `homework()` lên Omnicampus trước hạn **05/11/2026 18:00** và đạt **3.0 / 3.0 điểm**.
