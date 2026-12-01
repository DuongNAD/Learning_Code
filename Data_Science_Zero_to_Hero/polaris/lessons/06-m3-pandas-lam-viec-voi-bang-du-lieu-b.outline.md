# Đề cương bài học: M3 - pandas: làm việc với bảng dữ liệu: Thực hành và Mổ xẻ

- **Module:** M3 - M3 - pandas: làm việc với bảng dữ liệu
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 25 phút
- **Theme:** forest
- **Icon:** `ph:plugs-connected-duotone`

## 1. Mục tiêu (Đầu ra)
- [O2] Đọc CSV, chọn cột, lọc hàng, sắp xếp, xử lý giá trị thiếu.
- [O2] Tổng hợp bằng groupby và gộp hai bảng bằng merge.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F18] "DataFrame là cấu trúc dữ liệu hai chiều của pandas, giống một bảng có hàng và cột; read_csv() đọc file CSV thành DataFrame." — Nguồn: S5 @ Sec. Basic data structures; Sec. Importing and exporting data [Khóa học]
- [F19] "Group by trong pandas gồm ba bước: tách dữ liệu thành nhóm theo tiêu chí, áp dụng một hàm cho từng nhóm, rồi gộp kết quả lại." — Nguồn: S5 @ Sec. Grouping [Khóa học]
- [F20] "pandas phát hiện giá trị thiếu bằng isna() hoặc notna(), bỏ hàng hoặc cột thiếu bằng dropna(), và điền giá trị thay thế bằng fillna()." — Nguồn: S6 @ Sec. Values considered missing; Sec. Dropping missing data; Sec. Filling missing data [Khóa học]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "dropna() là cách đúng để xử lý mọi giá trị thiếu."
- **Nguyên nhân hiểu sai:** Bỏ hàng là cách nhanh nhất.
- **Bản chất đúng:** Bỏ hàng có thể mất nhiều dữ liệu hoặc làm lệch kết quả; xem tỉ lệ thiếu và lý do thiếu trước khi chọn bỏ hay điền.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "dropna() là cách đúng để xử lý mọi giá trị thiếu." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Đọc một CSV nhỏ, xem head(), shape, dtypes, describe(); dự đoán shape trước khi in.
  - *DoD:* Dự đoán shape và kiểu từng cột ghi trước khi chạy.
- **Cốt lõi (45'):** Trả lời 10 câu hỏi trên một bộ dữ liệu bán hàng mở (doanh thu theo tháng, sản phẩm bán chạy, khách hàng mua nhiều nhất...) bằng pandas.
  - *DoD:* Đúng ít nhất 8/10 câu so với đáp án kèm theo.
- **Thử thách (30'):** Gộp bảng đơn hàng với bảng khách hàng, tìm doanh thu theo thành phố và giải thích các hàng bị mất sau khi gộp.
  - *DoD:* Bảng kết quả và giải thích số hàng trước và sau merge.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M3 - pandas: làm việc với bảng dữ liệu: Phần lớn dữ liệu ngoài đời là bảng. pandas là công cụ hằng ngày để đọc, lọc, làm sạch và tổng hợp bảng.
2. DataFrame là bảng hai chiều có hàng và cột; read_csv đọc file thành DataFrame.
3. groupby = tách nhóm, áp hàm, gộp kết quả.
4. Quy tắc: Bỏ hàng có thể mất nhiều dữ liệu hoặc làm lệch kết quả; xem tỉ lệ thiếu và lý do thiếu trước khi chọn bỏ hay điền.
5. Checkpoint: Đúng ít nhất 8/10 câu phần Cốt lõi
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (predict) df[df['tuoi'] > 30] trả về gì?
   - *Đáp án:* Một DataFrame chỉ gồm các hàng có tuổi lớn hơn 30.
2. (remember) Ba bước của groupby là gì?
   - *Đáp án:* Tách nhóm, áp hàm cho từng nhóm, gộp kết quả.
3. (explain) Khi nào nên điền giá trị thiếu thay vì bỏ hàng?
   - *Đáp án:* Khi bỏ sẽ mất nhiều dữ liệu hoặc phần thiếu không ngẫu nhiên, và có cách điền hợp lý (trung vị, giá trị mặc định có ý nghĩa).
4. (apply) Tính doanh thu trung bình theo từng danh mục.
   - *Đáp án:* df.groupby('danh_muc')['doanh_thu'].mean()

## 8. Code liên quan (Materials)
- **10 minutes to pandas** (60 phút)  url: https://pandas.pydata.org/docs/user_guide/10min.html
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.
- **Working with missing data** (30 phút)  url: https://pandas.pydata.org/docs/user_guide/missing_data.html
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
