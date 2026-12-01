# Đề cương bài học: M2 - NumPy: tính toán trên cả mảng: Thực hành và Mổ xẻ

- **Module:** M2 - M2 - NumPy: tính toán trên cả mảng
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 25 phút
- **Theme:** ocean
- **Icon:** `ph:shield-check-duotone`

## 1. Mục tiêu (Đầu ra)
- [O2] Tạo, cắt và tính toán trên mảng NumPy một và hai chiều.
- [O2] Thay một vòng for bằng phép tính trên mảng và giải thích broadcasting.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F16] "Mọi phần tử của một mảng NumPy cùng một kiểu dữ liệu và mảng phải có dạng chữ nhật; nhờ vậy mảng nhanh hơn và tiết kiệm bộ nhớ hơn các cấu trúc ít ràng buộc." — Nguồn: S4 @ Sec. What is an array?, lines 100-113 [Khóa học]
- [F17] "Broadcasting cho phép tính toán giữa một mảng và một số, hoặc giữa hai mảng khác kích thước, mà không cần viết vòng lặp." — Nguồn: S4 @ Sec. Broadcasting [Khóa học]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "Mảng NumPy giống hệt list nên cộng hai mảng sẽ nối chúng lại."
- **Nguyên nhân hiểu sai:** Với list, + là phép nối.
- **Bản chất đúng:** Với mảng, + cộng từng cặp phần tử; muốn nối thì dùng np.concatenate.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "Mảng NumPy giống hệt list nên cộng hai mảng sẽ nối chúng lại." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Dự đoán kết quả của [1, 2] + [3, 4] và np.array([1, 2]) + np.array([3, 4]) trước khi chạy.
  - *DoD:* Hai dự đoán ghi trước và giải thích được khác biệt.
- **Cốt lõi (45'):** Đổi một mảng nhiệt độ độ C sang độ F, lọc ngày nóng, tính trung bình theo tuần trên mảng hai chiều, chỉ dùng phép tính mảng.
  - *DoD:* Kết quả khớp bản viết bằng vòng for và không có vòng for nào trong bản NumPy.
- **Thử thách (30'):** Đo thời gian tính bình phương của một triệu số bằng vòng for và bằng NumPy.
  - *DoD:* Bảng thời gian hai cách và một câu giải thích.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M2 - NumPy: tính toán trên cả mảng: Dữ liệu thường là hàng nghìn con số. NumPy tính cả mảng một lần thay vì từng số bằng vòng lặp, và là nền của pandas và scikit-learn.
2. Mảng NumPy cùng kiểu, dạng chữ nhật, nên nhanh và gọn hơn list.
3. Broadcasting cho phép tính giữa mảng và số, hoặc hai mảng khác kích thước, không cần vòng lặp.
4. Quy tắc: Với mảng, + cộng từng cặp phần tử; muốn nối thì dùng np.concatenate.
5. Checkpoint: Bài Cốt lõi không dùng vòng for
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (predict) np.array([1, 2, 3]) * 2 cho ra gì?
   - *Đáp án:* array([2, 4, 6]).
2. (explain) Vì sao mảng NumPy nhanh hơn list?
   - *Đáp án:* Các phần tử cùng kiểu và xếp liền nhau nên phép tính chạy trên cả khối bằng code đã biên dịch.
3. (remember) Shape của np.zeros((3, 4)) là gì?
   - *Đáp án:* (3, 4): 3 hàng, 4 cột.
4. (apply) Chuyển mảng giá USD sang VND bằng một dòng.
   - *Đáp án:* gia_vnd = gia_usd * ty_gia, broadcasting nhân từng phần tử với tỉ giá.

## 8. Code liên quan (Materials)
- **NumPy: the absolute basics for beginners** (60 phút)  url: https://numpy.org/doc/stable/user/absolute_beginners.html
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
