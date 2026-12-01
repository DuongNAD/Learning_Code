# Đề cương bài học: M11 - Học không giám sát: phân cụm: Thực hành và Mổ xẻ

- **Module:** M11 - M11 - Học không giám sát: phân cụm
- **Thời gian (when):** Theo lịch học
- **Thời lượng:** 25 phút
- **Theme:** forest
- **Icon:** `ph:cloud-sun-duotone`

## 1. Mục tiêu (Đầu ra)
- [O4] Phân cụm khách hàng bằng KMeans trên dữ liệu đã chuẩn hóa.
- [O5] Mô tả từng cụm bằng ngôn ngữ kinh doanh.

## 2. Dữ kiện có nguồn (Dùng cho slide `source`)
- [F35] "K-means chia mẫu thành các nhóm bằng cách cực tiểu inertia (tổng bình phương khoảng cách trong cụm) và cần biết trước số cụm." — Nguồn: S13 @ Sec. 2.3.2 K-means, para. 1 [Khóa học]

## 3. Hiểu lầm -> Phương án nhiễu cho Quiz
### Hiểu lầm 1: "Không cần chuẩn hóa dữ liệu trước khi chạy KMeans."
- **Nguyên nhân hiểu sai:** Thuật toán chạy được trên mọi số.
- **Bản chất đúng:** KMeans dùng khoảng cách, nên biến có thang đo lớn (ví dụ thu nhập) sẽ lấn át biến nhỏ (tuổi); hãy chuẩn hóa trước.
- **Gợi ý phương án nhiễu (distractor):** Đưa quan niệm sai "Không cần chuẩn hóa dữ liệu trước khi chạy KMeans." vào làm đáp án bẫy trong câu hỏi quiz trắc nghiệm.

## 4. Thực hành & Dự đoán (Predict-then-Run)
- **Khởi động (15'):** Dự đoán KMeans chia 6 điểm trên giấy thành 2 cụm thế nào, rồi chạy để kiểm.
  - *DoD:* Dự đoán và kết quả được so.
- **Cốt lõi (45'):** Phân cụm khách hàng theo tần suất mua, số tiền và thời gian từ lần mua cuối; chọn số cụm bằng đồ thị inertia.
  - *DoD:* Đồ thị inertia, số cụm được chọn có lý do, bảng mô tả từng cụm.
- **Thử thách (30'):** Chạy KMeans trước và sau khi chuẩn hóa, so sánh các cụm.
  - *DoD:* Hai kết quả và giải thích khác biệt.
*(Lưu ý: Không viết code giải bài tập ở đây; chỉ đưa ra ý tưởng slide bài tập và tiêu chuẩn hoàn thành DoD)*

## 5. Neo trí nhớ gợi ý (Memory Anchors)
- **Memory Palace (Lâu đài ký ức):** Đặt các bước thực thi tuần tự tại các vị trí quen thuộc trong nhà (Cửa chính -> Phòng khách -> Bàn làm việc -> Giá sách).
- **Picture Anchors (Hình ảnh trực quan):** Biểu tượng cụ thể cho các khái niệm trừu tượng (ví dụ: cái phích cắm cho MCP, cái cân cho token budget).
- **Analogy (Ẩn dụ):** So sánh cơ chế với đời sống thực tế và chỉ rõ ranh giới mà phép ẩn dụ không còn đúng.
- **Mnemonic:** Câu khẩu hiệu hoặc từ khóa tóm lược nguyên tắc bất biến.

## 6. Trang vở gợi ý (Notebook: 4-8 dòng chép tay)
```text
1. M11 - Học không giám sát: phân cụm: Khi không có nhãn, phân cụm giúp tìm nhóm khách hàng hay sản phẩm giống nhau để hành động khác nhau.
2. K-means cực tiểu inertia và cần biết trước số cụm.
4. Quy tắc: KMeans dùng khoảng cách, nên biến có thang đo lớn (ví dụ thu nhập) sẽ lấn át biến nhỏ (tuổi); hãy chuẩn hóa trước.
5. Checkpoint: Bảng mô tả cụm có lý do chọn số cụm
```

## 7. Tự kiểm tra (Quiz / Flashcards)
1. (remember) KMeans cần tham số nào bắt buộc phải chọn?
   - *Đáp án:* Số cụm n_clusters.
2. (explain) Inertia giảm khi tăng số cụm. Vậy có nên chọn số cụm thật lớn?
   - *Đáp án:* Không; inertia giảm dần tới 0 khi mỗi điểm là một cụm, hãy tìm điểm gãy (elbow) và cụm có ý nghĩa kinh doanh.
3. (predict) Chạy KMeans hai lần với random_state khác nhau, nhãn cụm có giống nhau không?
   - *Đáp án:* Có thể khác: số thứ tự cụm đổi chỗ, đôi khi cả cách chia cũng khác.
4. (apply) Đặt tên một cụm có tần suất mua cao và số tiền lớn.
   - *Đáp án:* Ví dụ "khách hàng trung thành giá trị cao", kèm hành động giữ chân phù hợp.

## 8. Code liên quan (Materials)
- **scikit-learn Clustering - K-means** (30 phút)  url: https://scikit-learn.org/stable/modules/clustering.html#k-means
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
