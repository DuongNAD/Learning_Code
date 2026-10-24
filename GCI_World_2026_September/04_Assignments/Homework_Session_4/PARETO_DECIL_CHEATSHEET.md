# Cẩm Nang Phân Tích Pareto (Decile Analysis) & Trực Quan Hóa Dữ Liệu

Chuyên đề: GCI World 2026 September · Session 4  
Phạm vi: `pd.qcut()`, `.rank()`, `groupby()`, `cumsum()`, Matplotlib Trục Kép (`twinx`)

---

## 1. Bản Chất Phân Tích Pareto & Decile Analysis

### 1.1 Nguyên Lý Pareto (Quy Luật 80/20)
- **Quy luật:** Khoảng 80% kết quả xuất phát từ 20% nguyên nhân hàng đầu.
  - Trong thương mại điện tử: 20% mặt hàng VIP tạo ra 80% tổng doanh thu.
  - Trong dịch vụ nội dung (anime, video streaming): 20% tác phẩm hàng đầu chiếm hơn 80% tổng lượt xem và hoàn thành (`Completed`).
- **Ứng dụng:** Giúp doanh nghiệp tập trung nguồn lực tối ưu vào nhóm khách hàng/sản phẩm có tác động lớn nhất thay vì dàn trải bình quân.

### 1.2 Phân Tích Decile (Decile Analysis)
- **Định nghĩa:** Chia toàn bộ khách hàng hoặc sản phẩm thành $n = 10$ nhóm có **kích thước bằng nhau** (mỗi nhóm chiếm đúng 10% tổng số đối tượng), sau khi đã xếp hạng giảm dần theo một chỉ số đo lường (như tổng chi tiêu, tổng số lượt xem).
  - **Group 1 (Top 10%):** Nhóm đối tượng có giá trị cao nhất.
  - **Group 2 (10% tiếp theo):** Nhóm có giá trị cao thứ hai.
  - ...
  - **Group 10 (Bottom 10%):** Nhóm đối tượng có giá trị thấp nhất.
- Khi $n = 5$, ta gọi là **Quintile Analysis** (mỗi nhóm chiếm 20%). Với $n$ tổng quát, phương pháp luận giữ nguyên tính bất biến.

---

## 2. Kỹ Thuật Pandas Trọng Tâm Cho Bài Toán

### 2.1 Sắp Xếp Dữ Liệu: `.sort_values()`
```python
# Sắp xếp giảm dần theo cột chỉ số
sorted_df = df.sort_values(by=metric_column, ascending=False).reset_index(drop=True)
```

### 2.2 Phân Vị Bằng Nhau: `pd.qcut()` vs `pd.cut()`
- `pd.cut(x, bins)`: Chia theo **khoảng cách giá trị bằng nhau** (Equal Interval). Ví dụ: Chia điểm từ 0 đến 100 thành 5 khoảng: [0-20], [20-40], ..., [80-100]. Số lượng phần tử mỗi khoảng có thể chênh lệch rất lớn.
- `pd.qcut(x, q)`: Chia theo **số lượng phần tử bằng nhau** (Quantiles / Equal Frequency). Mỗi nhóm chứa số lượng bản ghi bằng nhau $N / q$.

### 2.3 Xử Lý Bẫy Trùng Lặp (Duplicate Values Trap) Bằng `.rank()`
Khi dữ liệu có nhiều dòng mang cùng một giá trị, `pd.qcut()` có thể sinh lỗi:
```text
ValueError: Bin edges must be unique
```
**Giải pháp:** Chuyển đổi giá trị sang thứ hạng duy nhất trước khi phân nhóm:
```python
# method='first' đảm bảo nếu hai dòng có giá trị bằng nhau,
# dòng xuất hiện trước sẽ nhận thứ hạng trước, không bao giờ trùng lặp
ranks = df[metric_column].rank(method='first', ascending=False)
group_labels = pd.qcut(ranks, q=n, labels=False)
```

### 2.4 Tổng Hợp Theo Nhóm & Tính Tỷ Lệ
```python
# Tính tổng giá trị của từng nhóm
group_sums = df.groupby(group_labels)[metric_column].sum()

# Tính tỷ lệ đóng góp (Proportion) so với tổng toàn bộ
total_sum = df[metric_column].sum()
proportions = group_sums / total_sum
```

---

## 3. Kiến Trúc Biểu Đồ Pareto Với Trục Kép (Matplotlib Twinx)

Biểu đồ Pareto kết hợp 2 yếu tố trực quan:
1. **Biểu đồ cột (Bar chart):** Thể hiện tỷ lệ phần trăm độc lập của từng nhóm (đọc theo trục tung bên trái $y_1$).
2. **Biểu đồ đường tích lũy (Cumulative Line chart):** Thể hiện tổng tỷ lệ phần trăm tích lũy $\sum_{k=1}^m p_k$ (đọc theo trục tung bên phải $y_2$, từ 0% đến 100%).
3. **Đường chuẩn 80% (Reference line):** Đánh dấu ngưỡng 80% để quan sát điểm giao cắt (elbow point).

```python
import matplotlib.pyplot as plt
import numpy as np

# Tạo trục sơ cấp ax1
fig, ax1 = plt.subplots(figsize=(8, 5))

# Vẽ biểu đồ cột trên ax1
ax1.bar(range(n), proportions, color='steelblue', edgecolor='white')
ax1.set_xticks(range(n))
ax1.set_xticklabels([f"Group {i+1}" for i in range(n)], rotation=45, ha='right')
ax1.set_ylabel('Tỷ lệ từng nhóm (Proportion)', color='steelblue')

# Tạo trục thứ cấp ax2 chia sẻ chung trục hoành x
ax2 = ax1.twinx()
cum_proportions = np.cumsum(proportions)
ax2.plot(range(n), cum_proportions, color='red', marker='o', linewidth=2)
ax2.axhline(y=0.8, color='grey', linestyle='--', alpha=0.7, label='Mốc 80%')
ax2.set_ylim([0, 1.05])
ax2.set_ylabel('Tỷ lệ tích lũy (Cumulative %)', color='red')
ax2.legend(loc='center right')

plt.title('Biểu đồ Pareto - Phân tích mức độ tập trung')
plt.tight_layout()
plt.show()
```

---

## 4. Bảng Kiểm Tra Nhanh Tính Đúng Đắn Của Kết Quả

| Tiêu chí | Kỳ vọng | Cách kiểm tra code |
| :--- | :--- | :--- |
| Kiểu dữ liệu | `pd.Series` | `isinstance(result, pd.Series) == True` |
| Số lượng phần tử | Đúng $n$ phần tử | `len(result) == n` |
| Tên chỉ mục | `Group 1` đến `Group n` | `list(result.index) == [f'Group {i+1}' for i in range(n)]` |
| Thứ tự giá trị | Giảm dần liên tục | `result.is_monotonic_decreasing == True` |
| Tổng các giá trị | Bằng $1.0$ (chênh lệch $\le 10^{-6}$) | `np.isclose(result.sum(), 1.0) == True` |
