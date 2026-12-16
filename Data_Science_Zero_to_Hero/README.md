# Data Science từ số 0

Khóa học cho người chưa biết lập trình hay thống kê. Học xong, bạn tự làm được trọn một dự án dữ liệu: làm sạch dữ liệu bằng Python, pandas và SQL, mô tả và trực quan hóa, kiểm định giả thuyết đơn giản, xây và đánh giá mô hình bằng scikit-learn, rồi trình bày kết luận cho người không chuyên.

## Bắt đầu học

1. Mở `05_Slides/data-science-zero-to-hero/index.html` bằng trình duyệt. Đây là trang chủ khóa học, có tiến độ của bạn.
2. Học từng bài theo thứ tự. Phím → hoặc Space để đi tiếp, N để mở ghi chú chi tiết của slide.
3. Gặp slide "Chép vào vở" thì chép tay các dòng đó vào vở giấy.
4. Gặp slide "Đoán trước khi chạy" thì ghi dự đoán ra giấy trước rồi mới xem kết quả. Đoán sai thì ghi vào Sổ lỗi: điều mình nghĩ, kết quả thật, quy tắc rút ra.
5. Gặp slide "Dò code" thì bấm vào trình phát: code thật chạy từng dòng, đến mỗi điểm dừng bạn gõ dự đoán rồi mới được xem tiếp. Bấm Esc để trả bàn phím về cho slide.
6. Làm bài tập rồi chạy test. Test là người chấm, khóa không kèm lời giải mẫu.

Lộ trình đầy đủ (11 module, khoảng 51 giờ, kèm nguồn tài liệu cho từng ý): [ROADMAP.md](ROADMAP.md).

## Công cụ cần có

- Một tài khoản Google để dùng [Google Colab](https://colab.research.google.com), không cần cài gì.
- Hoặc Python 3.10 trở lên, Jupyter và pytest trên máy.

## Làm bài tập

Bài tập nằm trong `05_Slides/data-science-zero-to-hero/code/`, mỗi module một bộ:

- `mN_examples.py`: code ví dụ dùng trong slide, chạy được ngay.
- `mN_exercises.py`: 5 bài tập. Viết code vào chỗ `TODO`.
- `test_mN_exercises.py`: bộ test chấm bài. Bài Module 2 còn kiểm tra rằng bạn không dùng vòng for.
- `data/`: bảng bán hàng nhỏ tự soạn (mô phỏng) dùng từ Module 3.

Chạy test trên máy:

```bash
cd 05_Slides/data-science-zero-to-hero/code
python -m pytest test_m1_exercises.py
```

Đổi `m1` thành số module bạn đang học (`m2` đến `m6`). Module 6 (SQL) dùng SQLite có sẵn trong Python, không cần cài thêm.

Trong Colab: tải hai file `m1_exercises.py` và `test_m1_exercises.py` lên, sửa code trong file, rồi chạy ô `!python -m pytest test_m1_exercises.py`.

Xong Module 1 khi cả 5 test báo PASSED.

## Trạng thái

- Lộ trình 11 module: xong, đạt kiểm tra chất lượng (21 nguồn mở, 47 dữ kiện có trích dẫn).
- Slide: Module 1 đến Module 6 (bài 1-12) đã làm: Python, NumPy, pandas, trực quan hóa, thống kê, SQL. Các module sau có đề cương trong `polaris/lessons/`, slide làm từng đợt.

## Nguồn

Nội dung tự viết dựa trên tài liệu mở: Python Tutorial, NumPy và pandas documentation, Matplotlib, SQLite, scikit-learn User Guide và một số bài Wikipedia. Danh sách đầy đủ ở mục 10 của ROADMAP.md.
