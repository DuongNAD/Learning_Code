# Đề cương bài học: M5 - Thống kê cho Data Science: Thực hành và Mổ xẻ

- **Module:** M5 - M5 - Thống kê cho Data Science
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 25 phút
- **Theme:** daylight
- **Icon:** `ph:tree-structure-duotone`

## 1. Mục tiêu (Đầu ra)
- [O3] Tính và diễn giải trung bình, trung vị, độ lệch chuẩn.
- [O3] Đọc đúng khoảng tin cậy và p-value của một kiểm định đơn giản.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F22] "Độ lệch chuẩn đo mức độ phân tán của giá trị quanh trung bình: thấp thì các giá trị sát trung bình, cao thì trải rộng." — Nguồn: S17 @ Sec. lead, para. 1 [Mở rộng]
- [F23] "Độ lệch chuẩn là căn bậc hai của phương sai (trung bình bình phương độ lệch so với trung bình) và có cùng đơn vị với dữ liệu." — Nguồn: S17 @ Sec. lead, para. 2 [Mở rộng]
- [F24] "Mức tin cậy của một khoảng tin cậy không có nghĩa là xác suất tham số thật nằm trong một khoảng cụ thể tính từ mẫu; nó nói về tỉ lệ các khoảng chứa tham số khi lặp lại việc lấy mẫu." — Nguồn: S18 @ Sec. lead, para. 2 [Mở rộng]
- [F25] "p-value là xác suất thu được kết quả ít nhất cũng cực đoan như kết quả đã quan sát, với giả định giả thuyết không là đúng." — Nguồn: S19 @ Sec. lead, para. 1 [Mở rộng]
- [F26] "p-value không đo xác suất giả thuyết đang xét là đúng và không đo độ lớn hay tầm quan trọng của hiệu ứng." — Nguồn: S19 @ Sec. lead, para. 2 [Mở rộng]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "p-value nhỏ nghĩa là hiệu ứng lớn và quan trọng."
- **Nguyên nhân hiểu sai:** Nhầm "có ý nghĩa thống kê" với "có ý nghĩa thực tế".
- **Bản chất đúng:** p-value không đo độ lớn hiệu ứng; hãy báo cáo thêm chênh lệch thật và khoảng tin cậy của nó.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "p-value nhỏ nghĩa là hiệu ứng lớn và quan trọng." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Tính tay trung bình, trung vị và độ lệch chuẩn của [2, 4, 4, 4, 5, 5, 7, 9], rồi kiểm bằng NumPy.
  - *DoD:* Số tính tay khớp NumPy (ghi rõ dùng ddof nào).
- **Cốt lõi (45'):** Mô phỏng tung đồng xu bằng NumPy để thấy trung bình mẫu dao động; tính khoảng tin cậy cho trung bình một cột dữ liệu thật và làm một kiểm định t so sánh hai nhóm.
  - *DoD:* Notebook có đồ thị mô phỏng, khoảng tin cậy và một đoạn diễn giải p-value không mắc hiểu lầm ở mục Hiểu lầm.
- **Thử thách (30'):** Lặp lại 1000 lần việc lấy mẫu và tính khoảng tin cậy 95% từ một tổng thể biết trước; đếm bao nhiêu khoảng chứa trung bình thật.
  - *DoD:* Tỉ lệ đếm được và giải thích liên hệ với nghĩa của mức tin cậy.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M5 - Thống kê cho Data Science: Thống kê giúp phân biệt một khác biệt thật với may rủi, và nói được một con số chắc chắn đến đâu.
2. Độ lệch chuẩn đo độ phân tán quanh trung bình, là căn bậc hai của phương sai và cùng đơn vị với dữ liệu.
3. Mức tin cậy nói về tỉ lệ các khoảng chứa tham số khi lặp lại việc lấy mẫu, không phải xác suất cho một khoảng cụ thể.
4. Quy tắc: p-value không đo độ lớn hiệu ứng; hãy báo cáo thêm chênh lệch thật và khoảng tin cậy của nó.
5. Checkpoint: Notebook Cốt lõi đạt DoD
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (explain) Hai lớp có cùng điểm trung bình, lớp A độ lệch chuẩn nhỏ hơn. Điều đó nói gì?
   - *Đáp án:* Điểm lớp A sát trung bình hơn, đồng đều hơn.
2. (explain) Câu "có 95% xác suất trung bình thật nằm trong khoảng [4.1; 5.3]" đúng hay sai?
   - *Đáp án:* Sai theo cách hiểu tần suất: 95% là tỉ lệ các khoảng chứa tham số khi lặp lại việc lấy mẫu.
3. (predict) np.std([1, 1, 1]) bằng bao nhiêu?
   - *Đáp án:* 0.0, vì không có phân tán.
4. (remember) Giả thuyết không (H0) trong kiểm định so sánh hai nhóm thường là gì?
   - *Đáp án:* Hai nhóm có cùng trung bình, không có khác biệt.

## 8. Code liên quan (Materials)
- **Wikipedia: Standard deviation (phần đầu)** (20 phút)  url: https://en.wikipedia.org/wiki/Standard_deviation
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.
- **Wikipedia: Confidence interval (phần đầu)** (25 phút)  url: https://en.wikipedia.org/wiki/Confidence_interval
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.
- **Wikipedia: p-value (phần đầu)** (25 phút)  url: https://en.wikipedia.org/wiki/P-value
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
