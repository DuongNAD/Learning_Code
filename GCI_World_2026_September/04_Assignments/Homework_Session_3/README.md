# Tóm Tắt Nhiệm Vụ Bài Tập Session 3 (HW2): Cleaning & Aggregating Data Using Pandas

Chương trình: Global Consumer Intelligence (GCI World 2026 September) · Matsuo-Iwasawa Lab · Đại học Tokyo  
Tên bài tập: **Homework 2: Cleaning Data Using Pandas**  
Hạn chót (Deadline): **Thứ Năm, 15/10/2026 (11:00 UTC / 18:00 Giờ Việt Nam)**  
Thư mục làm việc: `04_Assignments/Homework_Session_3/`

---

## 1. Đề Bài & Mục Tiêu

Sử dụng tập dữ liệu **MyAnimeList dataset** (`data/anime.csv`), tính toán điểm đánh giá trung bình (`Score`) cho từng thể loại (`Type`), và trả về kết quả dưới dạng một đối tượng `pd.Series` được sắp xếp theo thứ tự giảm dần.

### Đặc tả Input / Output:
```python
homework(anime_data_extracted: pd.DataFrame) -> pd.Series
```

| Tham số | Kiểu dữ liệu | Mô tả |
| :--- | :--- | :--- |
| `anime_data_extracted` | `pd.DataFrame` | Bảng dữ liệu anime đã qua tiền xử lý (lọc bỏ các dòng có `Score == 'Unknown'` và ép kiểu cột `Score` sang số thực `float`). |
| **Giá trị trả về (`result`)** | `pd.Series` | Điểm `Score` trung bình cho từng `Type`, chỉ mục (index) là tên `Type`, sắp xếp giảm dần theo giá trị. |

### Ví dụ đầu ra mẫu:
```text
Type
TV         6.8XXXXX
Special    6.5XXXXX
Movie      6.4XXXXX
OVA        6.3XXXXX
ONA        6.1XXXXX
Music      5.8XXXXX
Name: Score, dtype: float64
```

---

## 2. Dữ Liệu & Khâu Chuẩn Bị (Preparation)

Tập dữ liệu đã được tải về sẵn trong thư mục `data/anime.csv` (dung lượng ~5.6 MB).

Quy trình tiền xử lý trước khi đưa vào hàm `homework()` (đã tích hợp trong `main.py`):
```python
import pandas as pd

anime_data = pd.read_csv('data/anime.csv')
anime_data_extracted = anime_data[anime_data['Score'] != 'Unknown'].copy()
anime_data_extracted['Score'] = pd.to_numeric(anime_data_extracted['Score'])
```
> **Lưu ý:** Không đặt đoạn mã đọc file hoặc tải dữ liệu bên trong hàm `homework()`. Hàm chỉ nhận tham số đầu vào là `anime_data_extracted`.

---

## 3. Bộ Kiểm Thử Mẫu (Test Cases)

### Test Case 1: Toàn bộ tập dữ liệu thực tế
- Đầu vào: `anime_data_extracted` từ `data/anime.csv`.
- Kỳ vọng: Kết quả trả về là một `pd.Series` có `TV` đứng đầu bảng với điểm trung bình ~6.8x, các giá trị giảm dần liên tục.

### Test Case 2: Tập dữ liệu nhỏ (Hand-checkable)
```python
case_2_data = pd.DataFrame({
    "Type": ["TV", "TV", "Movie", "Movie", "OVA"],
    "Score": [8.0, 6.0, 9.0, 7.0, 5.0],
})
```
- Điểm trung bình tính tay:
  + Movie: $(9.0 + 7.0) / 2 = 8.0$
  + TV: $(8.0 + 6.0) / 2 = 7.0$
  + OVA: $5.0 / 1 = 5.0$
- Đầu ra mong đợi:
```text
Type
Movie    8.0
TV       7.0
OVA      5.0
Name: Score, dtype: float64
```

---

## 4. Hướng Dẫn Nộp Bài Lên Omnicampus

1. Hoàn thiện logic trong hàm `homework(anime_data_extracted)` tại [main.py](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Homework_Session_3/main.py).
2. Xóa bỏ comment `# Write your answer here` hoặc các mã thử nghiệm bên trong hàm.
3. Sao chép **toàn bộ hàm `homework`** (từ dòng `def homework(...):` đến dòng `return result`).
4. Truy cập trang bài tập Session 3 trên OmniCampus, dán hàm vào ô nộp bài và nhấn **[Submit Python Code]**.
5. Điểm số mục tiêu: **3.0 / 3.0 điểm** (được phép nộp nhiều lần để đạt điểm tối đa).

---

## 5. Gợi Ý Tư Duy Socratic (DeepTutor Scaffolding)

- **Level 1 (Quan sát cấu trúc):** Bạn cần gom nhóm các dòng có cùng giá trị trong cột `Type` lại với nhau. Phương thức nào trong Pandas thực hiện việc phân nhóm theo cột?
- **Level 2 (Thuộc tính & Thống kê):** Sau khi gom nhóm theo `Type`, bạn muốn áp dụng hàm thống kê nào lên cột `Score`? (Gợi ý: `.mean()`).
- **Level 3 (Sắp xếp thứ tự):** Đối tượng trả về sau bước tính trung bình là một `pd.Series`. Phương thức nào của Series giúp sắp xếp các giá trị theo thứ tự từ lớn đến bé? (Gợi ý: Tham số `ascending=False`).
