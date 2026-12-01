# Đề cương bài học: M4 - Trực quan hóa: chọn đúng biểu đồ: Khái niệm cốt lõi

- **Module:** M4 - M4 - Trực quan hóa: chọn đúng biểu đồ
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 20 phút
- **Theme:** paper
- **Icon:** `ph:magnifying-glass-duotone`

## 1. Mục tiêu (Đầu ra)
- [O3] Vẽ histogram, bar, line, scatter, box bằng Matplotlib với tiêu đề, nhãn trục, đơn vị.
- [O3] Chọn loại biểu đồ theo câu hỏi: phân phối, so sánh, xu hướng hay quan hệ.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F21] "Matplotlib vẽ trên Figure, mỗi Figure chứa một hay nhiều Axes là vùng có hệ tọa độ; cách đơn giản nhất để tạo Figure có Axes là pyplot.subplots." — Nguồn: S7 @ Sec. A simple example, lines 24-28 [Khóa học]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "Biểu đồ tròn phù hợp để so sánh nhiều nhóm."
- **Nguyên nhân hiểu sai:** Biểu đồ tròn phổ biến trong báo cáo.
- **Bản chất đúng:** Mắt người so độ dài tốt hơn góc; với nhiều nhóm hãy dùng bar chart sắp xếp theo giá trị.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "Biểu đồ tròn phù hợp để so sánh nhiều nhóm." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Cho 4 câu hỏi, chọn loại biểu đồ cho từng câu trước khi vẽ.
  - *DoD:* 4 lựa chọn có lý do.
- **Cốt lõi (45'):** Vẽ 5 biểu đồ cho bộ dữ liệu bán hàng ở M3, mỗi biểu đồ trả lời một câu hỏi.
  - *DoD:* Mỗi biểu đồ có tiêu đề là câu trả lời, nhãn trục và đơn vị.
- **Thử thách (30'):** Lấy một biểu đồ gây hiểu lầm trên báo và vẽ lại cho đúng.
  - *DoD:* Hai bản trước và sau, kèm 3 điểm đã sửa.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M4 - Trực quan hóa: chọn đúng biểu đồ: Một biểu đồ đúng cho thấy điều mà bảng số che mất, và là cách nhanh nhất để thuyết phục người không chuyên.
2. Matplotlib vẽ trên Figure chứa các Axes; tạo bằng pyplot.subplots.
4. Quy tắc: Mắt người so độ dài tốt hơn góc; với nhiều nhóm hãy dùng bar chart sắp xếp theo giá trị.
5. Checkpoint: 5 biểu đồ đạt DoD
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (apply) Muốn xem phân phối chiều cao của 1000 người, dùng biểu đồ gì?
   - *Đáp án:* Histogram (hoặc box plot).
2. (explain) Figure và Axes khác nhau thế nào?
   - *Đáp án:* Figure là cả khung hình; Axes là một vùng vẽ có hệ trục bên trong nó.
3. (predict) fig, ax = plt.subplots(1, 2) tạo bao nhiêu vùng vẽ?
   - *Đáp án:* Hai Axes cạnh nhau trên một hàng.
4. (remember) Biểu đồ nào cho quan hệ giữa hai biến số?
   - *Đáp án:* Scatter plot.

## 8. Code liên quan (Materials)
- **Matplotlib Quick start guide** (45 phút)  url: https://matplotlib.org/stable/users/explain/quick_start.html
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
