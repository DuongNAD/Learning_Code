# Đề cương bài học: M8 - Machine Learning 1: hồi quy và train/test: Khái niệm cốt lõi

- **Module:** M8 - M8 - Machine Learning 1: hồi quy và train/test
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 20 phút
- **Theme:** paper
- **Icon:** `ph:bug-beetle-duotone`

## 1. Mục tiêu (Đầu ra)
- [O4] Huấn luyện hồi quy tuyến tính bằng scikit-learn và đánh giá trên tập test.
- [O4] Giải thích vì sao không đánh giá trên chính dữ liệu huấn luyện.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F28] "Trong scikit-learn, các mô hình gọi là estimator và được huấn luyện trên dữ liệu bằng phương thức fit." — Nguồn: S9 @ Sec. Fitting and predicting: estimator basics [Khóa học]
- [F29] "Học tham số và kiểm tra trên cùng một dữ liệu là sai phương pháp: mô hình chỉ nhớ lại nhãn sẽ đạt điểm tuyệt đối nhưng vô dụng trên dữ liệu mới (overfitting); vì vậy cần giữ riêng một phần dữ liệu làm tập test." — Nguồn: S10 @ Sec. 3.1 intro, para. 1 [Khóa học]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "Điểm trên dữ liệu huấn luyện cao là mô hình tốt."
- **Nguyên nhân hiểu sai:** Nhìn con số đẹp đầu tiên.
- **Bản chất đúng:** Mô hình có thể chỉ nhớ dữ liệu; đánh giá trên tập test chưa từng thấy.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "Điểm trên dữ liệu huấn luyện cao là mô hình tốt." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Dự đoán shape của X_train, X_test sau train_test_split với test_size=0.2 trên 1000 hàng, 5 cột.
  - *DoD:* Dự đoán ghi trước và khớp kết quả.
- **Cốt lõi (45'):** Dự đoán giá nhà bằng LinearRegression trên dữ liệu M7; so với mô hình luôn đoán trung bình (baseline) bằng MAE trên tập test.
  - *DoD:* Bảng MAE của baseline và mô hình, giải thích ý nghĩa MAE bằng đơn vị tiền.
- **Thử thách (30'):** Thêm biến bình phương của diện tích và so sánh lỗi train và test.
  - *DoD:* Bảng lỗi train và test của hai mô hình kèm nhận xét.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M8 - Machine Learning 1: hồi quy và train/test: Machine learning dùng dữ liệu cũ để dự đoán trường hợp mới. Bắt đầu từ hồi quy tuyến tính và cách đánh giá trung thực.
2. Mô hình scikit-learn là estimator, học từ dữ liệu bằng fit rồi dự đoán bằng predict.
3. Kiểm tra trên chính dữ liệu đã học là sai phương pháp; cần giữ riêng tập test.
4. Quy tắc: Mô hình có thể chỉ nhớ dữ liệu; đánh giá trên tập test chưa từng thấy.
5. Checkpoint: Bảng MAE baseline và mô hình
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (remember) model.fit(X_train, y_train) làm gì?
   - *Đáp án:* Học tham số của mô hình từ dữ liệu huấn luyện.
2. (explain) Vì sao cần baseline?
   - *Đáp án:* Để biết mô hình có thực sự tốt hơn cách đoán đơn giản nhất hay không.
3. (predict) train_test_split 1000 hàng với test_size=0.2 cho bao nhiêu hàng test?
   - *Đáp án:* 200 hàng.
4. (apply) MAE bằng 50 triệu đồng nghĩa là gì?
   - *Đáp án:* Trung bình mỗi dự đoán lệch khoảng 50 triệu đồng so với giá thật.

## 8. Code liên quan (Materials)
- **scikit-learn Getting Started** (30 phút)  url: https://scikit-learn.org/stable/getting_started.html
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.
- **Cross-validation - phần mở đầu** (20 phút)  url: https://scikit-learn.org/stable/modules/cross_validation.html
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
