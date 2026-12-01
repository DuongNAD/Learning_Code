# Đề cương bài học: M1 - Nhập môn: Data Science là gì và Python căn bản: Khái niệm cốt lõi

- **Module:** M1 - M1 - Nhập môn: Data Science là gì và Python căn bản
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 20 phút
- **Theme:** aurora
- **Icon:** `ph:arrows-clockwise-duotone`

## 1. Mục tiêu (Đầu ra)
- [O1] Giải thích được data science làm gì và đi qua những pha nào, rồi tạo và chạy được một notebook Colab.
- [O1] Viết được hàm Python nhỏ dùng biến, list, dict, if và for để xử lý một danh sách dữ liệu.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F1] "Data science là lĩnh vực liên ngành tập trung rút tri thức từ dữ liệu rồi dùng tri thức đó giải quyết vấn đề ở các lĩnh vực khác; công việc gồm chuẩn bị dữ liệu, đặt bài toán, phân tích và tóm tắt kết quả, kết hợp khoa học máy tính, toán, trực quan hóa, giao tiếp và hiểu biết kinh doanh." — Nguồn: S14 @ Sec. Foundations, para. 1 [Mở rộng]
- [F2] "Quy trình CRISP-DM chia dự án dữ liệu thành các pha: hiểu bài toán kinh doanh, hiểu dữ liệu, chuẩn bị dữ liệu, mô hình hóa, đánh giá và triển khai; thứ tự không cứng nhắc, thường phải quay lại pha trước, và quá trình lặp lại thành vòng." — Nguồn: S15 @ Sec. Major phases [Mở rộng]
- [F3] "Jupyter Notebook là môi trường tính toán tương tác chạy trên trình duyệt, gồm danh sách các ô (cell) có thứ tự, mỗi ô chứa code, văn bản Markdown, công thức, biểu đồ hay media." — Nguồn: S16 @ Sec. Jupyter Notebook, para. 1 [Mở rộng]
- [F4] "Một file notebook Jupyter là file JSON, thường có đuôi .ipynb; trong đó có ô Markdown để hiển thị, ô code để chạy và phần output của ô code." — Nguồn: S16 @ Sec. Jupyter Notebook, para. 3-4 [Mở rộng]
- [F5] "Chú thích trong Python bắt đầu bằng dấu # và kéo dài tới hết dòng; dấu # nằm trong chuỗi chỉ là ký tự bình thường." — Nguồn: S1 @ Sec. 3 intro, lines 70-74 [Khóa học]
- [F6] "Dấu = dùng để gán giá trị cho biến; dùng một biến chưa được gán sẽ gây lỗi." — Nguồn: S1 @ Sec. 3.1.1, lines 132-140 [Khóa học]
- [F7] "Số nguyên có kiểu int, số có phần thập phân có kiểu float; phép chia / luôn trả về float, còn phép chia lấy phần nguyên dùng //." — Nguồn: S1 @ Sec. 3.1.1, lines 106-112 [Khóa học]
- [F8] "Chuỗi (str) nối được bằng toán tử + và đánh chỉ số được, ký tự đầu tiên có chỉ số `0`; chuỗi không sửa được (immutable)." — Nguồn: S1 @ Sec. 3.1.2, lines 249, 288, 370 [Khóa học]
- [F9] "List viết bằng các phần tử cách nhau bởi dấu phẩy trong ngoặc vuông, có thể chứa kiểu khác nhau nhưng thường cùng một kiểu; khác với chuỗi, list sửa được (mutable) và append() thêm phần tử vào cuối." — Nguồn: S1 @ Sec. 3.1.3, lines 420-457 [Khóa học]
- [F10] "Thụt lề là cách Python gom các câu lệnh thành khối; mọi dòng trong cùng một khối phải thụt lề bằng nhau." — Nguồn: S1 @ Sec. 3.2, lines 571-578 [Khóa học]
- [F11] "Câu lệnh if có thể kèm nhiều nhánh elif và một nhánh else tùy chọn để chọn đường đi theo điều kiện." — Nguồn: S2 @ Sec. 4.1 [Khóa học]
- [F12] "Vòng for của Python duyệt qua từng phần tử của một dãy (list hoặc chuỗi) theo đúng thứ tự xuất hiện." — Nguồn: S2 @ Sec. 4.2, lines 95-100 [Khóa học]
- [F13] "range() sinh ra dãy số cộng; điểm kết thúc không bao giờ nằm trong dãy, ví dụ `range(10)` cho các số từ `0` đến `9`." — Nguồn: S2 @ Sec. 4.3, lines 132-143 [Khóa học]
- [F14] "Từ khóa def mở đầu định nghĩa hàm, theo sau là tên hàm và danh sách tham số trong ngoặc; thân hàm bắt đầu ở dòng sau và phải thụt lề; nên viết docstring mô tả hàm." — Nguồn: S2 @ Sec. 4.8, lines 513-523 [Khóa học]
- [F15] "Dictionary (dict) là tập các cặp khóa: giá trị với khóa không trùng nhau; cặp ngoặc nhọn rỗng {} tạo dict rỗng." — Nguồn: S3 @ Sec. 5.5, lines 551-555 [Khóa học]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "7 / 2 trong Python cho ra 3."
- **Nguyên nhân hiểu sai:** Quen phép chia nguyên của một số ngôn ngữ khác.
- **Bản chất đúng:** Phép / cho ra float (3.5); muốn lấy phần nguyên thì dùng //.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "7 / 2 trong Python cho ra 3." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

### Hiểu lầm 2: "range(1, 5) cho ra 1, 2, 3, 4, 5."
- **Nguyên nhân hiểu sai:** Nghĩ điểm kết thúc được tính vào.
- **Bản chất đúng:** Điểm kết thúc không nằm trong dãy: range(1, 5) cho 1, 2, 3, 4.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "range(1, 5) cho ra 1, 2, 3, 4, 5." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

### Hiểu lầm 3: "Thụt lề chỉ để code đẹp."
- **Nguyên nhân hiểu sai:** Nhiều ngôn ngữ dùng ngoặc nhọn để gom khối.
- **Bản chất đúng:** Trong Python thụt lề quyết định lệnh nào thuộc vòng lặp hay hàm; thụt sai là chương trình chạy sai hoặc báo lỗi.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "Thụt lề chỉ để code đẹp." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Trong Colab, trước khi chạy, ghi dự đoán kết quả và kiểu của: 7 / 2, 7 // 2, 'data' + 'science', 'data'[0], list(range(3)). Rồi chạy và so.
  - *DoD:* Bảng dự đoán và kết quả thật; mỗi chỗ đoán sai ghi một dòng vào Sổ lỗi.
- **Cốt lõi (45'):** Làm 5 bài trong 05_Slides/data-science-zero-to-hero/code/m1_exercises.py (đếm điểm đạt, tính trung bình, phân loại điểm, đếm tần suất bằng dict, lọc theo điều kiện) và chạy test_m1_exercises.py.
  - *DoD:* Cả 5 bài qua test mà không xem lời giải.
- **Thử thách (30'):** Viết hàm tom_tat(diem) nhận một list điểm và trả về dict gồm số lượng, nhỏ nhất, lớn nhất, trung bình và số người đạt, không dùng min, max, sum có sẵn.
  - *DoD:* Kết quả khớp với khi dùng min, max, sum trên 3 bộ dữ liệu tự chọn, kể cả list một phần tử.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M1 - Nhập môn: Data Science là gì và Python căn bản: Mọi công việc data science đều viết bằng code. Hiểu nghề này làm gì và nắm chắc vài viên gạch Python đầu tiên (biến, kiểu dữ liệu, list, dict, if, for, hàm) là đủ để đi hết phần còn lại của khóa.
2. Data science rút tri thức từ dữ liệu để giải quyết vấn đề thật: chuẩn bị dữ liệu, đặt bài toán, phân tích, tóm tắt.
3. Một dự án đi qua các pha CRISP-DM và thường phải quay vòng lại.
4. Quy tắc: Phép / cho ra float (3.5); muốn lấy phần nguyên thì dùng //.
5. Checkpoint: 5 bài tập M1 qua test
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (predict) Chạy `x = 10; x = x + 5; print(x / 5)` in ra gì?
   - *Đáp án:* 3.0, vì x thành 15 và phép / cho ra float.
2. (predict) for i in range(2, 6): print(i) in ra những số nào?
   - *Đáp án:* 2, 3, 4, 5. Điểm kết thúc 6 không nằm trong dãy.
3. (explain) Khi nào nên dùng dict thay vì list?
   - *Đáp án:* Khi cần tra cứu giá trị theo một khóa có ý nghĩa (tên, mã) thay vì theo vị trí; ví dụ đếm số lần xuất hiện của từng loại.
4. (remember) Kể tên các pha của CRISP-DM.
   - *Đáp án:* Hiểu bài toán kinh doanh, hiểu dữ liệu, chuẩn bị dữ liệu, mô hình hóa, đánh giá, triển khai.
5. (apply) Viết hàm binh_phuong(n) trả về n nhân n. Dòng nào phải thụt lề?
   - *Đáp án:* def binh_phuong(n): ... dòng return n * n nằm trong thân hàm nên phải thụt lề.

## 8. Code liên quan (Materials)
- **Slide bài 1a và 1b của khóa** (70 phút) path: `05_Slides/data-science-zero-to-hero` 
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.
- **The Python Tutorial - Ch. 3 An Informal Introduction** (30 phút)  url: https://docs.python.org/3/tutorial/introduction.html
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.
- **The Python Tutorial - Ch. 4.1 đến 4.3 và 4.8** (30 phút)  url: https://docs.python.org/3/tutorial/controlflow.html
  - Gợi ý slide: dùng slide `code` (hoặc `split` kèm `code`) với `file` và các dòng cốt lõi `lines`.
- **The Python Tutorial - Ch. 5.5 Dictionaries** (10 phút)  url: https://docs.python.org/3/tutorial/datastructures.html#dictionaries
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
