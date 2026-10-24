# Tóm Tắt Nhiệm Vụ Bài Tập Session 4 (HW3): Phân Tích Pareto (Decile Analysis) & Trực Quan Hóa Dữ Liệu

Chương trình: Global Consumer Intelligence (GCI World 2026 September) · Matsuo-Iwasawa Lab · Đại học Tokyo  
Tên bài tập: **Homework 3: Visualizing Data Using Matplotlib & Pareto Analysis**  
Hạn chót (Deadline): **Thứ Sáu, 23/10/2026 (08:00 UTC / 15:00 Giờ Việt Nam)** *(Khuyến nghị hoàn thành trước 22/10/2026 18:00)*  
Thư mục làm việc: `04_Assignments/Homework_Session_4/`  
Học liệu tham khảo: `03_Materials/04_Visualization/lec4_slides.pdf` và `lec4_notebook.ipynb`

---

## 1. Đề Bài & Mục Tiêu Nghiệp Vụ

Nhiệm vụ của bạn là thực hiện **Phân tích Pareto (Pareto / Decile Analysis)** trên tập dữ liệu anime **MyAnimeList** (`data/anime.csv`) gồm hơn 17.000 tác phẩm.

Nguyên lý Pareto (Quy luật 80/20) chỉ ra rằng trong nhiều hiện tượng kinh doanh, khoảng 80% kết quả xuất phát từ 20% nguyên nhân (ví dụ: 20% tác phẩm anime hàng đầu thu hút 80% tổng lượt xem/thành viên hoàn thành). Khi chia tập dữ liệu thành $n$ phần bằng nhau theo thứ hạng giảm dần của chỉ số, ta đo lường mức độ tập trung giá trị vào các nhóm dẫn đầu.

### 4 Bước Xử Lý Cần Triển Khai Trong Hàm:
1. **Sắp xếp theo chỉ số (Sort by Metric):** Sắp xếp các dòng trong `anime_data` theo thứ tự giảm dần dựa trên cột được chỉ định bởi tham số `metric_column`.
2. **Chia thành $n$ nhóm bằng nhau (Group into $n$ Equal Parts):** Giữ nguyên thứ tự đã sắp xếp, chia các dòng thành $n$ nhóm có kích thước bằng nhau ($n$ là số nguyên dương $\ge 1$). Sử dụng hàm phân vị `pd.qcut()` trên thứ hạng (rank) của giá trị với tham số `method='first'` để xử lý an toàn các giá trị trùng lặp (duplicate values).
3. **Tính tỷ lệ đóng góp của từng nhóm (Calculate Proportion):** Với mỗi nhóm, tính tỷ lệ phần trăm (proportion) tổng giá trị của `metric_column` trong nhóm đó so với tổng toàn bộ (`sum()`) của `metric_column` trên toàn tập dữ liệu (tổng tất cả các nhóm cộng lại bằng $1.0$).
4. **Sắp xếp và Đặt nhãn nhóm (Sort & Label Groups):** Sắp xếp các nhóm theo thứ tự giảm dần của tỷ lệ đóng góp, gán nhãn chỉ mục (index) lần lượt là `"Group 1"`, `"Group 2"`, ..., `"Group n"`. Trả về kết quả dưới dạng một đối tượng `pd.Series`.

---

## 2. Đặc Tả Input / Output (API Signature)

```python
homework(anime_data: pd.DataFrame, metric_column: str, n: int) -> pd.Series
```

| Tham số | Kiểu dữ liệu | Ý nghĩa |
| :--- | :--- | :--- |
| `anime_data` | `pd.DataFrame` | Bảng dữ liệu anime đã qua tiền xử lý chuẩn (xem mục 3). |
| `metric_column` | `str` | Tên cột số lượng dùng để phân tích Pareto (ví dụ: `'Completed'`, `'Members'`, `'Watching'`). |
| `n` | `int` | Số lượng nhóm cần chia đều ($n \in \mathbb{N}^*$, ví dụ $n=10$ cho decile, $n=5$ cho quintile). |
| **Giá trị trả về (`result`)** | `pd.Series` | Đối tượng Series chứa tỷ lệ đóng góp của từng nhóm, chỉ mục là `Group 1` .. `Group n`, sắp xếp giảm dần, tổng các giá trị bằng `1.0`. |

### Ví dụ đầu ra mẫu:
```text
Group 1    0.941235
Group 2    0.042109
Group 3    0.009871
Group 4    0.001642
Group 5    0.000421
Name: Completed, dtype: float64
```

---

## 3. Quy Trình Dữ Liệu & Tiền Xử Lý (Preparation)

Dữ liệu thô `anime.csv` (~17.562 dòng) đã được chuẩn bị sẵn tại `data/anime.csv`.

Quy trình tiền xử lý chính thức (theo chuẩn của ban tổ chức GCI World):
```python
import pandas as pd

anime_data_raw = pd.read_csv('data/anime.csv')
columns_to_keep = [
    'MAL_ID', 'Name', 'Score', 'Type', 'Episodes',
    'Members', 'Completed', 'Watching', 'Dropped', 'Popularity'
]
anime_data = anime_data_raw[columns_to_keep].copy()

# Loại bỏ các dòng khuyết hoặc có giá trị <= 0 ở các cột chỉ số đo lường chính
anime_data = anime_data.dropna(subset=['Members', 'Completed', 'Watching'])
anime_data = anime_data[
    (anime_data['Members'] > 0) &
    (anime_data['Completed'] > 0) &
    (anime_data['Watching'] > 0)
].reset_index(drop=True)
# Kết quả: 16.943 dòng hợp lệ
```

> **Lưu ý cốt tử:** Không đặt mã đọc file `read_csv`, tải dữ liệu hoặc lọc dữ liệu bên trong thân hàm `homework()`. Hàm chỉ nhận dữ liệu đã được làm sạch thông qua tham số `anime_data`.

---

## 4. Bộ Kiểm Thử Mẫu (Test Cases)

### Test Case 1: Toàn bộ tập dữ liệu thực tế (`Completed`, $n=10$)
- Tham số: `homework(anime_data, 'Completed', 10)`
- Yêu cầu: Trả về `pd.Series` gồm đúng 10 nhóm (`Group 1` đến `Group 10`), giá trị giảm dần liên tục, `Group 1` chiếm phần lớn tỷ lệ (khoảng >80%), tổng các giá trị bằng xấp xỉ `1.0`.

### Test Case 2: Tập dữ liệu nhỏ 4 dòng, chia 2 nhóm ($n=2$)
```python
case_2_data = pd.DataFrame({
    "Completed": [40, 30, 20, 10]
})
case_2_answer = homework(case_2_data, "Completed", 2)
```
- **Tính toán lý thuyết:**
  - Tổng toàn bộ: $40 + 30 + 20 + 10 = 100$.
  - Chia làm 2 nhóm đều: Nhóm 1 gồm [40, 30] (tổng 70), Nhóm 2 gồm [20, 10] (tổng 30).
  - Tỷ lệ: Nhóm 1 = $70 / 100 = 0.7$, Nhóm 2 = $30 / 100 = 0.3$.
- **Đầu ra kỳ vọng:**
```text
Group 1    0.7
Group 2    0.3
dtype: float64
```

### Test Case 3: Tập dữ liệu 6 dòng, chia 3 nhóm ($n=3$)
```python
case_3_data = pd.DataFrame({
    "Members": [60, 50, 40, 30, 20, 10]
})
case_3_answer = homework(case_3_data, "Members", 3)
```
- **Tính toán lý thuyết:**
  - Tổng toàn bộ: $60 + 50 + 40 + 30 + 20 + 10 = 210$.
  - Nhóm 1: $60 + 50 = 110 \rightarrow 110 / 210 \approx 0.523810$.
  - Nhóm 2: $40 + 30 = 70 \rightarrow 70 / 210 \approx 0.333333$.
  - Nhóm 3: $20 + 10 = 30 \rightarrow 30 / 210 \approx 0.142857$.
- **Đầu ra kỳ vọng:**
```text
Group 1    0.523810
Group 2    0.333333
Group 3    0.142857
dtype: float64
```

---

## 5. Các Bẫy Kỹ Thuật Thường Gặp (Common Pitfalls)

1. **Bẫy giá trị trùng lặp khi dùng `pd.qcut` trực tiếp:**
   Nếu áp dụng `pd.qcut(df[metric_column], n)` trực tiếp trên cột giá trị, khi dữ liệu có nhiều dòng trùng giá trị phân vị, Pandas sẽ ném lỗi `ValueError: Bin edges must be unique`. Đề bài yêu cầu: tính thứ hạng trước bằng `.rank(method='first')` hoặc phân nhóm trên thứ tự vị trí dòng đã sắp xếp để đảm bảo các nhóm có kích thước hoàn toàn bằng nhau.
2. **Bẫy đảo lộn chiều thứ tự nhóm:**
   Hàm phân vị mặc định có thể gán nhãn nhóm theo chiều tăng dần (nhóm 0 là giá trị bé nhất). Nhớ kiểm tra để gán `Group 1` là nhóm có tỷ lệ **lớn nhất** (nhóm anime có lượt xem cao nhất).
3. **Bẫy ép kiểu Series và Index:**
   Chỉ mục của Series kết quả bắt buộc phải là chuỗi `[f"Group {i+1}" for i in range(n)]`. Giá trị phải là số thực `float64` và tổng bằng $1.0$.
4. **Không đưa lệnh `import` hoặc `print` vào thân hàm khi submit:**
   Chỉ nộp duy nhất định nghĩa hàm `homework(...)`. Thư viện `pandas` và `numpy` đã được môi trường chấm thi nạp sẵn.

---

## 6. Gợi Ý Tư Duy Socratic (DeepTutor Scaffolding)

- **Level 1 (Quan sát cấu trúc dòng):** Sau khi sắp xếp giảm dần theo `metric_column`, dữ liệu đang nằm theo thứ tự từ lớn nhất đến nhỏ nhất. Nếu có $N$ dòng và cần chia $n$ nhóm, mỗi nhóm sẽ gồm xấp xỉ bao nhiêu phần tử?
- **Level 2 (Kỹ thuật phân nhóm đều):** Phương thức `.rank(method='first', ascending=False)` sẽ biến đổi các giá trị thành thứ hạng duy nhất từ 1 đến $N$. Khi đưa thứ hạng này vào `pd.qcut(..., q=n, labels=False)`, bạn thu được gì?
- **Level 3 (Tổng hợp & Tính tỷ lệ):** Bạn có thể dùng `df.groupby(group_labels)[metric_column].sum()` để tính tổng giá trị cho từng nhóm. Sau đó, làm thế nào để chuyển đổi tổng tuyệt đối thành tỷ lệ phần trăm so với tổng toàn bộ?
- **Level 4 (Định dạng đầu ra):** Đảm bảo sắp xếp các tỷ lệ theo thứ tự giảm dần (`.sort_values(ascending=False)`) và gán lại `.index = [f"Group {i+1}" for i in range(n)]`.

---

## 7. Tiêu Chuẩn Hoàn Thành (Definition of Done - DoD)

- [ ] File [main.py](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_4/main.py) được hoàn thiện hàm `homework()`.
- [ ] Chạy kiểm thử tự động với lệnh `python main.py` vượt qua toàn bộ 3 test cases:
  - Test Case 2 khớp chính xác `[0.7, 0.3]` (`np.isclose == True`).
  - Test Case 3 khớp chính xác `[0.523810, 0.333333, 0.142857]`.
  - Test Case 1 chạy trên toàn bộ `data/anime.csv` trả về 10 nhóm với tổng tỷ lệ bằng `1.0`.
- [ ] Nộp hàm lên nền tảng Omnicampus Autograder và đạt điểm tuyệt đối **3.0 / 3.0 điểm**.
