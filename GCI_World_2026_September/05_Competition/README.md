# In-Class Competition: Home Credit Default Risk (GCI World 2026 September)

Chương trình: Global Consumer Intelligence (GCI World 2026 September) · Matsuo-Iwasawa Lab · Đại học Tokyo  
Tên cuộc thi: **Home Credit Default Risk**  
Ngày mở: **02/10/2026**  
Hạn chót nộp bài (Deadline): **Thứ Sáu, 20/11/2026 (01:00 UTC / 08:00 Giờ Việt Nam)**  
Công bố bảng xếp hạng cuối cùng: **17/12/2026 (Session 14)**  
Thư mục làm việc: [05_Competition/](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/05_Competition)

---

## 1. Mục Tiêu Bài Toán

Dự đoán xác suất một khách hàng gặp khó khăn thanh toán (vỡ nợ khoản vay — `TARGET = 1`) dựa trên thông tin hồ sơ vay và lịch sử tín dụng được cung cấp.
- `TARGET = 1`: Khách hàng gặp khó khăn thanh toán (default).
- `TARGET = 0`: Khách hàng thanh toán bình thường.
- **Metric đánh giá:** **ROC-AUC** (Area Under the ROC Curve) tính giữa xác suất dự đoán và nhãn thực tế trên tập test.

---

## 2. Cấu Trúc Dữ Liệu & Tài Liệu Trong Thư Mục

- [README.ipynb](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/05_Competition/README.ipynb): Thể lệ chính thức, quy định và hướng dẫn cuộc thi.
- [tutorial.ipynb](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/05_Competition/tutorial.ipynb): Notebook baseline mẫu của ban tổ chức (sử dụng 5 đặc trưng cơ bản để tạo `output/submission.csv`).
- [competition_tutorial.pptx](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/05_Competition/competition_tutorial.pptx): Slide hướng dẫn chiến lược tham gia Competition.
- [HomeCredit_columns_description.xlsx](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/05_Competition/HomeCredit_columns_description.xlsx): Bảng giải nghĩa chi tiết từng cột dữ liệu.
- `input/`:
  - `train.csv` (~44.2 MB): Tập dữ liệu huấn luyện có cột nhãn `TARGET`.
  - `test.csv` (~15.8 MB): Tập dữ liệu kiểm tra cần dự đoán xác suất.
  - `sample_submission.csv`: File mẫu định dạng nộp bài (`SK_ID_CURR,TARGET`).

---

## 3. Quy Định Bắt Buộc (Rules)

1. **Cấm sử dụng dữ liệu ngoài (No External Data):** Chỉ được phép sử dụng dữ liệu trong `input/train.csv` và `input/test.csv`.
2. **Cấm gán nhãn thủ công (No Hand-Labeling):** Mọi dự đoán phải được sinh tự động từ mô hình học máy có khả năng tổng quát hóa; không được gán tay hoặc viết luật cứng cho từng dòng cụ thể của tập test.
3. **Đảm bảo tính tái lập (Reproducibility):** Bắt buộc cố định `random_state` / `seed` trong mọi bước chia dữ liệu và huấn luyện mô hình.
4. **Nộp mã nguồn đối với ứng viên Honors / Outstanding:** Học viên hướng tới danh hiệu **Honors** (top 20% Competition) hoặc **Outstanding** bắt buộc phải nộp kèm mã nguồn tái tạo lại đúng file CSV đã submit cuối cùng.
5. **Cơ chế chấm điểm Public vs Private Leaderboard:**
   - Trong thời gian thi, điểm trên Omnicampus là **Public Leaderboard** (chấm trên một phần tập test).
   - Sau 20/11/2026 08:00 VN, hệ thống chấm **Private Leaderboard** trên toàn bộ tập test dựa vào **file submit cuối cùng (last submitted file)**.

---

## 4. Định Dạng File Nộp (Submission Format)

File CSV nộp lên Omnicampus phải có đúng 2 cột `SK_ID_CURR` và `TARGET` (giá trị xác suất liên tục trong $[0, 1]$, không phải nhãn nhị phân `0/1`):

```csv
SK_ID_CURR,TARGET
171202,0.084215
171203,0.192341
...
```

> Nếu sai định dạng cột hoặc có giá trị `NaN`, hệ thống Omnicampus sẽ trả về điểm `-1`.

---

## 5. Lộ Trình Thực Hành & Tiêu Chuẩn Hoàn Thành (DoD)

- [ ] Chạy [tutorial.ipynb](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/05_Competition/tutorial.ipynb), sinh file baseline `submission.csv` và nộp lượt đầu tiên lên Omnicampus.
- [ ] Thiết lập quy trình **Stratified 5-Fold Cross-Validation** cục bộ tính điểm ROC-AUC OOF (Out-of-Fold) và ghi nhận vào nhật ký `experiments.md`.
- [ ] Khám phá dữ liệu (EDA), xử lý giá trị khuyết (`DAYS_EMPLOYED = 365243`, `EXT_SOURCE_1/2/3`), tạo đặc trưng tỷ lệ tài chính (`CREDIT_INCOME_RATIO`, `ANNUITY_INCOME_RATIO`, `CREDIT_TERM`).
- [ ] Huấn luyện và tinh chỉnh mô hình Gradient Boosted Decision Trees (`LightGBM`, `XGBoost`, `CatBoost`), hoàn thành nộp bản cuối cùng kèm code tái lập trước **20/11/2026 08:00 VN**.
