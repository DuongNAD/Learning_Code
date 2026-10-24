# Cẩm Nang Cú Pháp Pandas (Pandas Cheatsheet)

Tài liệu tham khảo nhanh các cú pháp cốt lõi và thông dụng nhất trong thư viện Pandas (`import pandas as pd`), phục vụ phân tích, làm sạch và xử lý dữ liệu.

---

## 1. Đọc & Xuất Dữ Liệu (Data I/O)

| Cú pháp | Kiểu trả về | Tác dụng | Code mẫu |
| :--- | :--- | :--- | :--- |
| `pd.read_csv('filepath')` | `DataFrame` | Đọc dữ liệu từ file CSV vào DataFrame | `df = pd.read_csv('data/anime.csv')` |
| `df.to_csv('filepath', index=False)` | `None` | Xuất DataFrame ra file CSV (bỏ cột index) | `df.to_csv('clean_output.csv', index=False)` |
| `pd.read_excel('filepath')` | `DataFrame` | Đọc dữ liệu từ file Excel | `df = pd.read_excel('report.xlsx')` |

---

## 2. Khám Phá & Quan Sát Cấu Trúc (Exploration)

| Cú pháp | Kiểu trả về | Tác dụng | Code mẫu |
| :--- | :--- | :--- | :--- |
| `df.head(n=5)` | `DataFrame` | Xem `n` dòng đầu tiên (mặc định 5 dòng) | `df.head(10)` |
| `df.tail(n=5)` | `DataFrame` | Xem `n` dòng cuối cùng | `df.tail(3)` |
| `df.shape` | `tuple` | Kích thước bảng dạng `(số_dòng, số_cột)` | `rows, cols = df.shape` |
| `df.columns` | `Index` | Danh sách tên tất cả các cột trong bảng | `print(df.columns)` |
| `df.dtypes` | `Series` | Kiểu dữ liệu của từng cột | `print(df.dtypes)` |
| `df.info()` | `None` | Tổng quan: số dòng, số cột, kiểu dữ liệu, dung lượng RAM, số ô không rỗng | `df.info()` |
| `df.describe()` | `DataFrame` | Bảng thống kê mô tả (count, mean, std, min, 25%, 50%, 75%, max) cho các cột số | `df.describe()` |

---

## 3. Trích Xuất & Lọc Dữ Liệu (Indexing & Filtering)

| Cú pháp | Kiểu trả về | Tác dụng | Code mẫu |
| :--- | :--- | :--- | :--- |
| `df['col']` | `Series` | Trích xuất **1 cột duy nhất** | `scores = df['Score']` |
| `df[['col1', 'col2']]` | `DataFrame` | Trích xuất **nhiều cột cùng lúc** (dùng 2 cặp ngoặc vuông `[[]]`) | `subset = df[['Type', 'Score']]` |
| `df[condition]` | `DataFrame` | Lọc các dòng thỏa mãn điều kiện logic (Boolean Indexing) | `high_score = df[df['Score'] >= 8.0]` |
| `df[df['col'] != val]` | `DataFrame` | Lọc loại bỏ các dòng có giá trị chỉ định | `valid = df[df['Score'] != 'Unknown']` |
| `df[(c1) & (c2)]` | `DataFrame` | Lọc kết hợp điều kiện VÀ (`&`) | `df[(df['Score'] > 8) & (df['Type'] == 'TV')]` |
| `df[(c1) \| (c2)]` | `DataFrame` | Lọc kết hợp điều kiện HOẶC (`\|`) | `df[(df['Type'] == 'TV') \| (df['Type'] == 'Movie')]` |
| `df.copy()` | `DataFrame` | Tạo bản sao độc lập trong RAM, tránh cảnh báo `SettingWithCopyWarning` | `clean_df = df[df['Score'] != 'Unknown'].copy()` |

---

## 4. Làm Sạch & Ép Kiểu Dữ Liệu (Data Cleaning & Casting)

| Cú pháp | Kiểu trả về | Tác dụng | Code mẫu |
| :--- | :--- | :--- | :--- |
| `pd.to_numeric(series)` | `Series` | Chuyển đổi dữ liệu từ dạng chuỗi ký tự (text) sang số thực (`float64`) | `df['Score'] = pd.to_numeric(df['Score'])` |
| `series.astype(dtype)` | `Series` | Ép kiểu dữ liệu (`int`, `float`, `str`, `category`) | `df['Episodes'] = df['Episodes'].astype(int)` |
| `df.isna()` hoặc `df.isnull()` | `DataFrame` | Kiểm tra vị trí các ô bị rỗng (`NaN`), trả về `True`/`False` | `df['Score'].isna().sum()` (đếm số ô rỗng) |
| `df.dropna(subset=['col'])` | `DataFrame` | Xóa các dòng bị rỗng ở các cột chỉ định | `df = df.dropna(subset=['Score'])` |
| `df.fillna(val)` | `DataFrame/Series`| Điền giá trị thay thế vào tất cả các ô bị rỗng (`NaN`) | `df['Score'] = df['Score'].fillna(0.0)` |
| `series.str.strip()` | `Series` | Cắt bỏ khoảng trắng thừa ở đầu và cuối chuỗi chữ | `df['Name'] = df['Name'].str.strip()` |

---

## 5. Gom Nhóm & Tính Thống Kê (Aggregation & Grouping)

| Cú pháp | Kiểu trả về | Tác dụng | Code mẫu |
| :--- | :--- | :--- | :--- |
| `df.groupby('col')` | `DataFrameGroupBy` | Gom nhóm dữ liệu theo các giá trị của một cột | `grouped = df.groupby('Type')` |
| `grouped['col'].mean()` | `Series` | Tính giá trị trung bình cộng theo từng nhóm | `df.groupby('Type')['Score'].mean()` |
| `grouped['col'].sum()` | `Series` | Tính tổng giá trị theo từng nhóm | `df.groupby('Type')['Episodes'].sum()` |
| `grouped['col'].count()` | `Series` | Đếm số phần tử hợp lệ trong mỗi nhóm | `df.groupby('Type')['Score'].count()` |
| `grouped['col'].max()` | `Series` | Lấy giá trị lớn nhất trong mỗi nhóm | `df.groupby('Type')['Score'].max()` |
| `grouped['col'].min()` | `Series` | Lấy giá trị nhỏ nhất trong mỗi nhóm | `df.groupby('Type')['Score'].min()` |
| `grouped['col'].agg(['mean', 'max'])` | `DataFrame` | Áp dụng đồng thời nhiều hàm thống kê | `df.groupby('Type')['Score'].agg(['mean', 'count'])` |
| `series.value_counts()` | `Series` | Đếm tần suất xuất hiện của mỗi giá trị trong cột | `df['Type'].value_counts()` |

---

## 6. Sắp Xếp Dữ Liệu (Sorting)

| Cú pháp | Kiểu trả về | Tác dụng | Code mẫu |
| :--- | :--- | :--- | :--- |
| `series.sort_values(ascending=False)` | `Series` | Sắp xếp Series giảm dần (từ lớn đến bé) | `mean_scores.sort_values(ascending=False)` |
| `series.sort_values(ascending=True)` | `Series` | Sắp xếp Series tăng dần (mặc định) | `mean_scores.sort_values()` |
| `df.sort_values(by='col', ascending=False)` | `DataFrame` | Sắp xếp cả bảng DataFrame theo giá trị của một cột | `df.sort_values(by='Score', ascending=False)` |
| `df.sort_index()` | `DataFrame/Series` | Sắp xếp dữ liệu theo thứ tự nhãn chỉ mục (Index) | `series.sort_index()` |

---

## 7. Cấu Hình Hiển Thị Terminal (Display Options)

| Cú pháp | Tác dụng | Code mẫu |
| :--- | :--- | :--- |
| `pd.set_option('display.max_columns', None)` | Hiển thị tất cả các cột, không bị dấu `...` che khuất | `pd.set_option('display.max_columns', None)` |
| `pd.set_option('display.max_rows', None)` | Hiển thị tất cả các dòng mà không rút gọn | `pd.set_option('display.max_rows', 50)` |
| `pd.set_option('display.width', 1000)` | Tăng độ rộng màn hình console để không bị tự xuống dòng | `pd.set_option('display.width', 1000)` |
| `pd.reset_option('all')` | Khôi phục toàn bộ cài đặt hiển thị về mặc định của Pandas | `pd.reset_option('all')` |

---

## 8. Chuỗi Xử Lý Điển Hình (Method Chaining Pattern)

Kỹ thuật kết nối các phương thức liên hoàn để giải quyết bài toán gom nhóm thống kê:

```python
result = (
    clean_data
    .groupby('Type')['Score']         # 1. Gom nhóm theo Type, chọn cột Score
    .mean()                            # 2. Tính trung bình
    .sort_values(ascending=False)      # 3. Sắp xếp giảm dần
)
```
