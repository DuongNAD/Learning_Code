# Đề cương bài học: M7 - EDA và làm sạch dữ liệu từ đầu đến cuối: Thực hành và Mổ xẻ

- **Module:** M7 - M7 - EDA và làm sạch dữ liệu từ đầu đến cuối
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 25 phút
- **Theme:** forest
- **Icon:** `ph:arrows-clockwise-duotone`

## 1. Mục tiêu (Đầu ra)
- [O3] Viết báo cáo EDA một trang với biểu đồ và thống kê mô tả.
- [O5] Trình bày 3 phát hiện cho người không chuyên, nêu rõ giới hạn của dữ liệu.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F2] "Quy trình CRISP-DM chia dự án dữ liệu thành các pha: hiểu bài toán kinh doanh, hiểu dữ liệu, chuẩn bị dữ liệu, mô hình hóa, đánh giá và triển khai; thứ tự không cứng nhắc, thường phải quay lại pha trước, và quá trình lặp lại thành vòng." — Nguồn: S15 @ Sec. Major phases [Mở rộng]
- [F20] "pandas phát hiện giá trị thiếu bằng isna() hoặc notna(), bỏ hàng hoặc cột thiếu bằng dropna(), và điền giá trị thay thế bằng fillna()." — Nguồn: S6 @ Sec. Values considered missing; Sec. Dropping missing data; Sec. Filling missing data [Khóa học]
- [F22] "Độ lệch chuẩn đo mức độ phân tán của giá trị quanh trung bình: thấp thì các giá trị sát trung bình, cao thì trải rộng." — Nguồn: S17 @ Sec. lead, para. 1 [Mở rộng]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "Tương quan cao nghĩa là biến này gây ra biến kia."
- **Nguyên nhân hiểu sai:** Hai đường cùng tăng trông như nhân quả.
- **Bản chất đúng:** Tương quan chỉ cho thấy cùng biến động; có thể do biến thứ ba hoặc trùng hợp. Muốn nói nhân quả cần thí nghiệm hoặc thiết kế phù hợp.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "Tương quan cao nghĩa là biến này gây ra biến kia." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Viết danh sách 10 câu hỏi EDA cho một bộ dữ liệu mới trước khi mở nó.
  - *DoD:* 10 câu hỏi cụ thể, đo được.
- **Cốt lõi (45'):** Làm EDA đầy đủ trên một bộ dữ liệu mở (ví dụ giá nhà): kiểm tra kiểu, thiếu, trùng, ngoại lai; phân phối từng biến; quan hệ với biến mục tiêu.
  - *DoD:* Báo cáo một trang có ít nhất 4 biểu đồ có chú thích và danh sách các bước làm sạch đã làm.
- **Thử thách (30'):** Viết hàm làm sạch dùng lại được cho bộ dữ liệu trên và kiểm bằng assert.
  - *DoD:* Chạy lại từ file gốc cho đúng kết quả, các assert đều qua.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M7 - EDA và làm sạch dữ liệu từ đầu đến cuối: Phần lớn thời gian của một dự án nằm ở hiểu và chuẩn bị dữ liệu. Làm tốt bước này thì mô hình mới đáng tin.
2. EDA thuộc pha hiểu và chuẩn bị dữ liệu của CRISP-DM, và thường phải quay lại nhiều lần.
3. Kiểm tra và xử lý giá trị thiếu, xem phân tán của từng biến trước khi kết luận.
4. Quy tắc: Tương quan chỉ cho thấy cùng biến động; có thể do biến thứ ba hoặc trùng hợp. Muốn nói nhân quả cần thí nghiệm hoặc thiết kế phù hợp.
5. Checkpoint: Báo cáo EDA một trang đạt DoD
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (explain) Bạn thấy cột tuổi có giá trị 250. Làm gì trước khi xóa?
   - *Đáp án:* Tìm nguồn gốc: lỗi nhập, đơn vị khác hay mã đặc biệt; ghi lại quyết định và lý do.
2. (predict) df.duplicated().sum() trả về gì?
   - *Đáp án:* Số hàng trùng lặp hoàn toàn với một hàng trước đó.
3. (remember) EDA thuộc những pha nào của CRISP-DM?
   - *Đáp án:* Hiểu dữ liệu và chuẩn bị dữ liệu.
4. (apply) Doanh số kem và số vụ đuối nước cùng tăng vào mùa hè. Kết luận gì?
   - *Đáp án:* Chỉ là tương quan; biến thứ ba là thời tiết nóng, không phải kem gây đuối nước.

## 8. Code liên quan (Materials)
- **Wikipedia: CRISP-DM** (15 phút)  url: https://en.wikipedia.org/wiki/Cross-industry_standard_process_for_data_mining
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.
- **Working with missing data** (15 phút)  url: https://pandas.pydata.org/docs/user_guide/missing_data.html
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
