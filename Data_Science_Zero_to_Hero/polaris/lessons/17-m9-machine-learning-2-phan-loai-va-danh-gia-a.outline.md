# Đề cương bài học: M9 - Machine Learning 2: phân loại và đánh giá: Khái niệm cốt lõi

- **Module:** M9 - M9 - Machine Learning 2: phân loại và đánh giá
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 20 phút
- **Theme:** aurora
- **Icon:** `ph:shield-check-duotone`

## 1. Mục tiêu (Đầu ra)
- [O4] Huấn luyện logistic regression và cây quyết định, đánh giá bằng precision, recall và cross-validation.
- [O4] Chọn chỉ số theo chi phí của từng loại sai.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F29] "Học tham số và kiểm tra trên cùng một dữ liệu là sai phương pháp: mô hình chỉ nhớ lại nhãn sẽ đạt điểm tuyệt đối nhưng vô dụng trên dữ liệu mới (overfitting); vì vậy cần giữ riêng một phần dữ liệu làm tập test." — Nguồn: S10 @ Sec. 3.1 intro, para. 1 [Khóa học]
- [F30] "Trong k-fold cross-validation, tập train được chia thành k phần; mỗi lượt huấn luyện trên k-1 phần và đánh giá trên phần còn lại, kết quả báo cáo là trung bình các lượt; vẫn nên giữ một tập test cho đánh giá cuối." — Nguồn: S10 @ Sec. 3.1 intro, para. 4-5 [Khóa học]
- [F31] "Precision là khả năng mô hình không gán nhãn dương cho mẫu âm; recall là khả năng mô hình tìm ra đủ các mẫu dương." — Nguồn: S12 @ Sec. 3.4.4.9 Precision, recall and F-measures [Khóa học]
- [F34] "Overfitting là khi mô hình khớp quá sát dữ liệu hiện có nên dự đoán kém trên dữ liệu mới; underfitting là khi mô hình không nắm được cấu trúc của dữ liệu, ví dụ dùng mô hình tuyến tính cho dữ liệu phi tuyến." — Nguồn: S20 @ Sec. lead, para. 1-2 [Mở rộng]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "Accuracy cao là đủ để tin mô hình phân loại."
- **Nguyên nhân hiểu sai:** Accuracy dễ hiểu nhất.
- **Bản chất đúng:** Khi lớp dương hiếm (ví dụ gian lận), mô hình đoán toàn âm vẫn có accuracy cao; xem thêm precision và recall.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "Accuracy cao là đủ để tin mô hình phân loại." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Từ một confusion matrix cho sẵn, tính tay accuracy, precision, recall.
  - *DoD:* Ba con số khớp sklearn.metrics.
- **Cốt lõi (45'):** Dự đoán khách hàng rời bỏ trên một bộ dữ liệu mở bằng logistic regression và cây quyết định, so sánh bằng 5-fold cross-validation.
  - *DoD:* Bảng precision, recall, F1 trung bình và độ lệch chuẩn qua các fold, kèm lựa chọn mô hình có lý do.
- **Thử thách (30'):** Đổi ngưỡng xác suất của logistic regression và vẽ precision, recall theo ngưỡng.
  - *DoD:* Biểu đồ và ngưỡng được chọn theo một giả định chi phí ghi rõ.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M9 - Machine Learning 2: phân loại và đánh giá: Nhiều bài toán thật là có hay không: khách có rời đi, giao dịch có gian lận. Chọn sai chỉ số thì một mô hình vô dụng vẫn trông rất tốt.
2. k-fold cross-validation huấn luyện trên k-1 phần, đánh giá trên phần còn lại và lấy trung bình; vẫn giữ tập test cuối.
3. Precision: không báo nhầm mẫu âm thành dương; recall: tìm đủ mẫu dương.
4. Quy tắc: Khi lớp dương hiếm (ví dụ gian lận), mô hình đoán toàn âm vẫn có accuracy cao; xem thêm precision và recall.
5. Checkpoint: Bảng so sánh hai mô hình qua cross-validation
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (predict) 99% giao dịch là hợp lệ. Mô hình đoán mọi giao dịch là hợp lệ có accuracy bao nhiêu, recall lớp gian lận bao nhiêu?
   - *Đáp án:* Accuracy khoảng 99%, recall lớp gian lận bằng 0.
2. (apply) Bài toán sàng lọc bệnh nên ưu tiên precision hay recall?
   - *Đáp án:* Recall, vì bỏ sót người bệnh tốn kém hơn báo nhầm rồi kiểm tra lại.
3. (remember) Mô tả 5-fold cross-validation.
   - *Đáp án:* Chia tập train thành 5 phần; 5 lượt, mỗi lượt học trên 4 phần và đánh giá trên phần còn lại; lấy trung bình.
4. (explain) Lỗi train rất thấp, lỗi test cao. Đó là gì?
   - *Đáp án:* Overfitting: mô hình khớp quá sát dữ liệu huấn luyện.

## 8. Code liên quan (Materials)
- **Cross-validation - k-fold** (30 phút)  url: https://scikit-learn.org/stable/modules/cross_validation.html
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.
- **Metrics - Precision, recall and F-measures** (30 phút)  url: https://scikit-learn.org/stable/modules/model_evaluation.html#precision-recall-and-f-measures
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.

## 9. Dàn ý Slide đề xuất (Slide Plan Skeleton)
1. `title`: Tiêu đề bài học và cam kết đầu ra rõ ràng
2. `statement` / `split` / `definition` / `formula`: Trực giác nền tảng và lý thuyết cốt lõi kèm citation `source`
3. `palace` / `anchors` / `analogy` / `mnemonic`: Neo trí nhớ (Memory anchors)
4. `notebook`: Trang vở ghi chép (Notebook 4-8 dòng chép tay)
5. `code` (file + lines) theo sau bởi `trace` (Mira): Đọc code thật, xem code chạy từng dòng và dự đoán tại mỗi điểm dừng; chỉ dùng `predict` cho đầu ra không thể trace được
6. `exercise` (dễ -> khó) / `quiz` (phương án nhiễu từ hiểu lầm) / `cloze`
7. `palace` với mode "recall": Đi bộ hồi tưởng (Recall walk)
8. `summary`: Tổng kết kiến thức và bài tập tiếp theo
