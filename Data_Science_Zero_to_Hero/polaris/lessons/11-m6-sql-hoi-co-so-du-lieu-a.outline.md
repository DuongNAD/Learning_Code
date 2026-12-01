# Đề cương bài học: M6 - SQL: hỏi cơ sở dữ liệu: Khái niệm cốt lõi

- **Module:** M6 - M6 - SQL: hỏi cơ sở dữ liệu
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 20 phút
- **Theme:** titanium
- **Icon:** `ph:shield-warning-duotone`

## 1. Mục tiêu (Đầu ra)
- [O2] Viết SELECT với WHERE, ORDER BY, GROUP BY, HAVING và JOIN.
- [O2] Viết lại một phân tích pandas bằng SQL và so kết quả.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F27] "Trong SQL, mệnh đề WHERE được tính cho từng hàng; chỉ hàng cho kết quả đúng mới được giữ, hàng cho kết quả sai hoặc NULL bị loại." — Nguồn: S8 @ Sec. 2.3 WHERE clause filtering [Khóa học]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "WHERE cot = NULL tìm được các hàng thiếu giá trị."
- **Nguyên nhân hiểu sai:** Quen so sánh bằng dấu =.
- **Bản chất đúng:** So sánh với NULL cho NULL nên hàng bị loại; dùng WHERE cot IS NULL.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "WHERE cot = NULL tìm được các hàng thiếu giá trị." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Nạp DataFrame ở M3 vào SQLite bằng df.to_sql và chạy SELECT * ... LIMIT 5.
  - *DoD:* Truy vấn chạy được trong notebook.
- **Cốt lõi (45'):** Viết lại 5 câu hỏi của M3 bằng SQL và so với kết quả pandas.
  - *DoD:* Cả 5 câu cho kết quả giống pandas.
- **Thử thách (30'):** Viết truy vấn tìm top 3 sản phẩm mỗi tháng bằng hàm cửa sổ (window function).
  - *DoD:* Kết quả khớp cách làm bằng pandas.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M6 - SQL: hỏi cơ sở dữ liệu: Dữ liệu doanh nghiệp nằm trong cơ sở dữ liệu. SQL là kỹ năng gần như mọi tin tuyển data đều yêu cầu.
2. WHERE xét từng hàng và chỉ giữ hàng cho kết quả đúng; hàng cho sai hoặc NULL bị loại.
4. Quy tắc: So sánh với NULL cho NULL nên hàng bị loại; dùng WHERE cot IS NULL.
5. Checkpoint: 5 câu SQL khớp pandas
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (predict) SELECT COUNT(*) FROM don_hang WHERE gia > 100 trả về gì?
   - *Đáp án:* Số đơn hàng có giá lớn hơn 100; hàng có giá NULL không được tính.
2. (explain) WHERE và HAVING khác nhau thế nào?
   - *Đáp án:* WHERE lọc hàng trước khi nhóm; HAVING lọc nhóm sau GROUP BY.
3. (apply) Câu SQL tương đương df.groupby('thanh_pho')['doanh_thu'].sum()?
   - *Đáp án:* SELECT thanh_pho, SUM(doanh_thu) FROM bang GROUP BY thanh_pho;
4. (remember) INNER JOIN giữ lại những hàng nào?
   - *Đáp án:* Những hàng có khóa khớp ở cả hai bảng.

## 8. Code liên quan (Materials)
- **SQLite - SELECT** (40 phút)  url: https://www.sqlite.org/lang_select.html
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
