# Đề cương bài học: M10 - Pipeline, đặc trưng và rò rỉ dữ liệu: Khái niệm cốt lõi

- **Module:** M10 - M10 - Pipeline, đặc trưng và rò rỉ dữ liệu
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 20 phút
- **Theme:** titanium
- **Icon:** `ph:plugs-connected-duotone`

## 1. Mục tiêu (Đầu ra)
- [O4] Gom tiền xử lý và mô hình vào một Pipeline với ColumnTransformer.
- [O4] Phát hiện và sửa một lỗi rò rỉ dữ liệu.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F32] "Rò rỉ dữ liệu xảy ra khi thông tin không có lúc dự đoán lại được dùng khi xây mô hình, khiến đánh giá quá lạc quan; quy tắc chung là không bao giờ gọi fit trên dữ liệu test." — Nguồn: S11 @ Sec. 12.2 Data leakage [Khóa học]
- [F33] "Một pipeline thường gồm bước tiền xử lý biến đổi hoặc điền dữ liệu, rồi một mô hình dự đoán cuối cùng." — Nguồn: S9 @ Sec. Transformers and pre-processors [Khóa học]
- [F34] "Overfitting là khi mô hình khớp quá sát dữ liệu hiện có nên dự đoán kém trên dữ liệu mới; underfitting là khi mô hình không nắm được cấu trúc của dữ liệu, ví dụ dùng mô hình tuyến tính cho dữ liệu phi tuyến." — Nguồn: S20 @ Sec. lead, para. 1-2 [Mở rộng]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "Chuẩn hóa cả bộ dữ liệu rồi mới chia train/test cũng không sao."
- **Nguyên nhân hiểu sai:** Trông như chỉ là bước chuẩn bị.
- **Bản chất đúng:** Khi đó trung bình và độ lệch chuẩn của tập test lọt vào quá trình huấn luyện; fit bộ chuẩn hóa chỉ trên train, tốt nhất là trong Pipeline.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "Chuẩn hóa cả bộ dữ liệu rồi mới chia train/test cũng không sao." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Đọc một đoạn code có rò rỉ dữ liệu và chỉ ra dòng gây lỗi trước khi chạy.
  - *DoD:* Chỉ đúng dòng và giải thích.
- **Cốt lõi (45'):** Viết lại bài M9 bằng Pipeline + ColumnTransformer (điền thiếu, one-hot, chuẩn hóa) và cross_val_score.
  - *DoD:* Không còn bước nào fit ngoài Pipeline; điểm cross-validation được báo cáo.
- **Thử thách (30'):** Tạo cố ý một cột rò rỉ (ví dụ biến chỉ có sau khi khách đã rời bỏ) và cho thấy điểm trở nên quá đẹp.
  - *DoD:* Hai bảng điểm có và không có cột đó, kèm giải thích.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M10 - Pipeline, đặc trưng và rò rỉ dữ liệu: Mô hình tốt trên notebook nhưng tệ ngoài đời thường do rò rỉ dữ liệu hoặc tiền xử lý không nhất quán. Pipeline giải quyết cả hai.
2. Rò rỉ dữ liệu làm đánh giá quá lạc quan; quy tắc: không gọi fit trên dữ liệu test.
3. Pipeline nối tiền xử lý và mô hình dự đoán thành một khối.
4. Quy tắc: Khi đó trung bình và độ lệch chuẩn của tập test lọt vào quá trình huấn luyện; fit bộ chuẩn hóa chỉ trên train, tốt nhất là trong Pipeline.
5. Checkpoint: Pipeline hoàn chỉnh không còn fit ngoài
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (explain) scaler.fit_transform(X) trên cả bộ dữ liệu rồi mới chia train/test. Vấn đề là gì?
   - *Đáp án:* Thống kê của tập test đã lọt vào bước huấn luyện, đánh giá quá lạc quan.
2. (predict) Trong Pipeline([('scaler', ...), ('model', ...)]), gọi pipe.fit(X_train, y_train) thì scaler được fit trên dữ liệu nào?
   - *Đáp án:* Chỉ trên X_train.
3. (remember) Một pipeline thường gồm những phần nào?
   - *Đáp án:* Các bước tiền xử lý rồi một mô hình dự đoán cuối.
4. (apply) Cột "ngày hủy hợp đồng" có nên dùng để dự đoán khách rời bỏ không?
   - *Đáp án:* Không; thông tin này chỉ có sau khi khách đã rời bỏ, dùng sẽ gây rò rỉ.

## 8. Code liên quan (Materials)
- **Common pitfalls - Data leakage** (40 phút)  url: https://scikit-learn.org/stable/common_pitfalls.html
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.
- **Getting Started - Pipelines** (20 phút)  url: https://scikit-learn.org/stable/getting_started.html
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
