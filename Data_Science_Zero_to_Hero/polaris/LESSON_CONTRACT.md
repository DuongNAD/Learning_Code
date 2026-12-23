# Lesson contract v2 (agent-facing)

Shared rules for every agent that writes or edits a lesson of the course "Data Science từ số 0".
Learner-facing text is Vietnamese with correct diacritics, no emoji. This file is for agents only.

Paths: `COURSE` = `D:/02_Learning_Knowledge/Data_Science_Zero_to_Hero/05_Slides/data-science-zero-to-hero`,
`CODE` = `COURSE/code`, `NB` = `COURSE/notebooks`, facts and captures in `../../polaris/` (seen from `COURSE`).

## 1. The learner

An adult who has never programmed, never studied statistics, and does not know what a file path, a terminal,
a function, a library or a test is. They know phone apps, basic Excel at most, and school arithmetic
(+ - x /, percent, average). They study alone, one or two parts of about 10 minutes at a time, with nobody to ask.
Success = they can explain the idea in their own words and do the exercises without a solution.

Test every sentence with: "would my mother, who has only used Excel, understand this, given only the earlier lessons?"

## 2. Lesson map and concept ledger

Labels: a lesson is "Bài M.K" (module.lesson), an exercise is "Bài tập N". Never write bare "bài 7" for a lesson.
A lesson may use ONLY concepts introduced in its own row or in rows above it. If you need something else,
teach it first in one slide or choose another way to write the code.

| Label | dir | Title | New concepts introduced here |
|---|---|---|---|
| 0.1 | 00-m0-data-science-la-gi | Data Science làm gì? | dữ liệu, bảng, hàng, cột, file CSV, câu hỏi dữ liệu, CRISP-DM. NO code |
| 0.2 | 00b-m0-chay-dong-code-dau-tien | Dòng code đầu tiên | chương trình, Python, notebook, Colab, ô code/ô chữ, chạy ô, thứ tự chạy, print(), chú thích #, lỗi SyntaxError và NameError |
| 1.1 | 01-m1-nhap-mon-data-science-la-gi-va-python-can-ban-a | Biến và số | biến, gán =, gán lại, int, float, + - * / // % **, thứ tự ưu tiên, type() |
| 1.2 | 01b-m1-chuoi-va-so-sanh | Chuỗi, đúng/sai | str, nối chuỗi, chỉ số từ 0, len(), f-string (kể cả :.1f), int() float() str(), bool, == != < <= > >=, and or not, TypeError |
| 1.3 | 01c-m1-list-va-dict | List và dict | list, chỉ số, chỉ số âm, cắt lát, gán phần tử, phương thức và dấu chấm (.append), len/sum/min/max trên list, dict, lấy/sửa/thêm khóa, in, list các dict, IndexError, KeyError |
| 1.4 | 01d-m1-if-va-vong-for | if và vòng for | khối và thụt lề, if/elif/else, for, range, mẫu cộng dồn, mẫu đếm, mẫu lọc vào list mới, IndentationError |
| 1.5 | 02-m1-nhap-mon-data-science-la-gi-va-python-can-ban-b | Hàm | def, tham số, đối số, return khác print, giá trị mặc định, docstring, None, import, mẫu đếm bằng dict với .get |
| 1.6 | 02b-m1-doc-loi-va-cham-bai | Đọc lỗi và tự chấm bài | traceback, đọc từ dòng cuối, file .py, NotImplementedError, assert, pytest, PASSED/FAILED, quy trình làm bài tập |
| 2.1 | 03-m2-numpy-tinh-toan-tren-ca-mang-a | Mảng NumPy | import ... as, np.array, dtype, shape, 2 chiều, phép tính cả mảng, broadcasting với một số, lọc bằng điều kiện, axis, mean/sum/max |
| 2.2 | 04-m2-numpy-tinh-toan-tren-ca-mang-b | NumPy: thực hành | std, chuẩn hóa, đếm True bằng sum, đo thời gian |
| 3.1 | 05-m3-pandas-lam-viec-voi-bang-du-lieu-a | DataFrame | DataFrame, Series, index, đường dẫn file, read_csv, shape/head/dtypes, chọn cột, lọc hàng, loc/iloc, NaN, isna, dropna, fillna, describe |
| 3.2 | 06-m3-pandas-lam-viec-voi-bang-du-lieu-b | groupby và merge | groupby, sort_values, merge inner/left |
| 3.3 | 06b-m3-ngay-thang-va-cot-moi | Cột mới và ngày tháng | copy, tạo cột, ghép điều kiện & và dấu ngoặc, value_counts, to_datetime, .dt.month, groupby nhiều phép tính (agg), chuỗi thao tác nối bằng dấu chấm |
| 4.1 | 07-m4-truc-quan-hoa-chon-dung-bieu-do-a | Chọn biểu đồ | Figure, Axes, subplots, bar, hist, plot, scatter, boxplot (tứ phân vị giải thích bằng lời) |
| 4.2 | 08-m4-truc-quan-hoa-chon-dung-bieu-do-b | Vẽ đúng | tiêu đề là câu trả lời, nhãn trục, đơn vị, trục cắt, savefig |
| 5.1 | 09-m5-thong-ke-cho-data-science-a | Tâm và độ trải | trung bình, trung vị, ngoại lai, độ lệch chuẩn (từng bước), ký hiệu tổng |
| 5.2 | 09b-m5-mau-va-tong-the | Mẫu và tổng thể | tổng thể, mẫu, ngẫu nhiên, seed, mô phỏng, chia n hay n - 1 (ddof) |
| 5.3 | 10-m5-thong-ke-cho-data-science-b | Sai số chuẩn và khoảng tin cậy | trung bình mẫu dao động, sai số chuẩn, khoảng tin cậy 95% |
| 5.4 | 10b-m5-p-value | p-value | giả thuyết không, hoán vị, p-value, kiểm định t (chỉ dùng và đọc) |
| 6.1 | 11-m6-sql-hoi-co-so-du-lieu-a | SELECT và WHERE | cơ sở dữ liệu, bảng SQL, SELECT, FROM, WHERE, ORDER BY, LIMIT, NULL, COUNT |
| 6.2 | 12-m6-sql-hoi-co-so-du-lieu-b | GROUP BY và JOIN | GROUP BY, HAVING, SUM, INNER JOIN, LEFT JOIN |
| 6.3 | 12b-m6-ham-cua-so | Hàm cửa sổ (Mở rộng) | OVER, PARTITION BY, ROW_NUMBER, truy vấn con WITH |
| 7.1 | 13-m7-eda-va-lam-sach-du-lieu-tu-dau-den-cuoi-a | EDA: khám bệnh dữ liệu | EDA, danh sách kiểm tra, ô trống, trùng lặp, sai kiểu, ngoại lai, nhãn viết lệch |
| 7.2 | 14-m7-eda-va-lam-sach-du-lieu-tu-dau-den-cuoi-b | Làm sạch từng bước | .str.strip/.str.lower/.str.replace, astype, drop_duplicates, điền trung vị, hàm làm sạch dùng lại, assert kiểm dữ liệu |
| 7.3 | 14b-m7-tuong-quan-va-ke-chuyen | Tương quan và kể chuyện | hệ số tương quan, tương quan không phải nhân quả, 3 phát hiện + giới hạn cho người không chuyên |
| 8.1 | 15-m8-machine-learning-1-hoi-quy-va-train-test-a | Dự đoán bằng một đường thẳng | machine learning, đặc trưng X, mục tiêu y, y = a*x + b, sai số, MAE, tìm đường tốt hơn |
| 8.2 | 16-m8-machine-learning-1-hoi-quy-va-train-test-b | scikit-learn: fit, predict, test | mô hình là đối tượng, fit, predict, coef_, train/test, baseline, random_state |
| 8.3 | 16b-m8-overfitting | Học vẹt và học hiểu | overfitting, underfitting, lỗi train so với lỗi test, thêm đặc trưng |
| 9.1 | 17-m9-machine-learning-2-phan-loai-va-danh-gia-a | Đúng bao nhiêu là đủ? | phân loại, ma trận nhầm lẫn, accuracy, precision, recall, F1, lớp hiếm |
| 9.2 | 17b-m9-logistic-va-nguong | Logistic regression và ngưỡng | xác suất dự đoán, hàm logistic (trực giác), predict_proba, ngưỡng, đánh đổi, stratify |
| 9.3 | 18-m9-machine-learning-2-phan-loai-va-danh-gia-b | Cây quyết định và cross-validation | cây quyết định, max_depth, k-fold, so sánh mô hình |
| 10.1 | 19-m10-pipeline-dac-trung-va-ro-ri-du-lieu-a | Rò rỉ dữ liệu | rò rỉ, fit chỉ trên train, StandardScaler, SimpleImputer, Pipeline |
| 10.2 | 20-m10-pipeline-dac-trung-va-ro-ri-du-lieu-b | ColumnTransformer | one-hot, cột số và cột chữ, ColumnTransformer, cross_val_score trên Pipeline |
| 11.1 | 21-m11-hoc-khong-giam-sat-phan-cum-a | k-means | học không giám sát, cụm, khoảng cách, tâm, inertia, elbow, vì sao chuẩn hóa |
| 11.2 | 22-m11-hoc-khong-giam-sat-phan-cum-b | Phân cụm khách hàng | RFM, đặt tên cụm, hành động kinh doanh |
| 12.1 | 23-m12-du-an-cuoi-khoa | Dự án cuối khóa | chọn câu hỏi, kế hoạch 6 bước, README dự án, 5 slide cho người không chuyên, danh sách tự chấm |

## 2b. Parts: the unit the learner actually opens

The learner asked for smaller pieces (2026-12-23). A lesson M.K is a GROUP of 2-3 parts: M.Ka, M.Kb, M.Kc. Each part is its own
folder with its own deck of 8-12 slides (hard maximum 14), about 10 minutes, ONE idea. Part a keeps the dir of section 2; part b is
`<dir>-b`, part c is `<dir>-c`. A part may use only the parts above it. This table splits the concepts of section 2:

| Part | dir | Title | The one idea |
|---|---|---|---|
| 0.1a | 00-m0-data-science-la-gi | Dữ liệu là gì? | dữ liệu, bảng, hàng, cột, file CSV, câu hỏi trả lời được và không trả lời được |
| 0.1b | 00-m0-data-science-la-gi-b | Người làm dữ liệu làm gì? | data science, năm kỹ năng, vòng CRISP-DM, cách học khóa này và Sổ lỗi |
| 0.2a | 00b-m0-chay-dong-code-dau-tien | Mở Colab, chạy ô đầu tiên | chương trình, Python, notebook, ô code và ô chữ, Shift + Enter, print, chú thích |
| 0.2b | 00b-m0-chay-dong-code-dau-tien-b | Hai lỗi đầu tiên | thứ tự chạy ô, SyntaxError, NameError, đọc dòng cuối |
| 1.1a | 01-m1-nhap-mon-data-science-la-gi-va-python-can-ban-a | Biến: đặt tên cho giá trị | biến, gán, gán lại, x = x + 5 |
| 1.1b | 01-m1-nhap-mon-data-science-la-gi-va-python-can-ban-a-b | Phép tính và kiểu số | int, float, + - * / // % **, thứ tự ưu tiên, type() |
| 1.2a | 01b-m1-chuoi-va-so-sanh | Chuỗi: làm việc với chữ | str, nối, chỉ số từ 0, len |
| 1.2b | 01b-m1-chuoi-va-so-sanh-b | f-string và đổi kiểu | f-string, :.1f, int() float() str(), TypeError |
| 1.2c | 01b-m1-chuoi-va-so-sanh-c | Đúng hay sai | bool, == != < <= > >=, = khác ==, and or not |
| 1.3a | 01c-m1-list-va-dict | List: nhiều giá trị, một tên | list, chỉ số, chỉ số âm, sửa phần tử, IndexError |
| 1.3b | 01c-m1-list-va-dict-b | Thêm, cắt, tính nhanh | phương thức và dấu chấm, append, cắt lát, len sum min max |
| 1.3c | 01c-m1-list-va-dict-c | Dict: ngăn kéo có nhãn | dict, lấy sửa thêm khóa, in, KeyError, list các dict là một bảng nhỏ |
| 1.4a | 01d-m1-if-va-vong-for | if: máy biết chọn | khối và thụt lề, if elif else, IndentationError |
| 1.4b | 01d-m1-if-va-vong-for-b | for: làm lại nhiều lần | for trên list, range, bảng giá trị từng vòng |
| 1.4c | 01d-m1-if-va-vong-for-c | Ba mẫu vòng lặp | cộng dồn, đếm, lọc vào list mới, lỗi thụt sai một bậc |
| 1.5a | 02-m1-nhap-mon-data-science-la-gi-va-python-can-ban-b | Hàm: công thức dùng lại | def, tham số và đối số, gọi hàm |
| 1.5b | 02-m1-nhap-mon-data-science-la-gi-va-python-can-ban-b-b | return khác print | return, None, giá trị mặc định, docstring |
| 1.5c | 02-m1-nhap-mon-data-science-la-gi-va-python-can-ban-b-c | import và đếm bằng dict | import, mẫu của 1.4 đặt trong hàm, .get để đếm |
| 1.6a | 02b-m1-doc-loi-va-cham-bai | Đọc thông báo lỗi | traceback hai tầng, đọc từ dòng cuối, file .py |
| 1.6b | 02b-m1-doc-loi-va-cham-bai-b | Để máy chấm bài | assert, pytest, PASSED và FAILED, NotImplementedError, quy trình 5 bước |
| 1.6c | 02b-m1-doc-loi-va-cham-bai-c | Luyện: 5 bài tập Module 1 | 5 slide exercise của m1_exercises.py, chỉ gợi ý |
| 2.1a | 03-m2-numpy-tinh-toan-tren-ca-mang-a | Mảng: tính cả dãy một lúc | import numpy as np, np.array, dtype, phép tính cả mảng, broadcasting với một số |
| 2.1b | 03-m2-numpy-tinh-toan-tren-ca-mang-a-b | Lọc mảng bằng câu hỏi | mảng True/False, mặt nạ, đếm True |
| 2.1c | 03-m2-numpy-tinh-toan-tren-ca-mang-a-c | Bảng số và axis | 2 chiều, shape, axis, mean/sum/max theo hàng và cột |
| 2.2a | 04-m2-numpy-tinh-toan-tren-ca-mang-b | Độ lệch chuẩn và chuẩn hóa | std, chuẩn hóa trên bảng số nhỏ, đo thời gian |
| 2.2b | 04-m2-numpy-tinh-toan-tren-ca-mang-b-b | Luyện: 5 bài tập Module 2 | mỗi mẫu một ví dụ trên dữ liệu khác rồi bài tập, chỉ gợi ý |
| 3.1a | 05-m3-pandas-lam-viec-voi-bang-du-lieu-a | Mở một bảng từ file | đường dẫn, read_csv, FileNotFoundError, shape head dtypes, index, describe |
| 3.1b | 05-m3-pandas-lam-viec-voi-bang-du-lieu-a-b | Chọn cột, lọc hàng | chọn cột, lọc hai bước, loc, iloc |
| 3.1c | 05-m3-pandas-lam-viec-voi-bang-du-lieu-a-c | Ô trống | NaN, isna, dropna, fillna, bỏ hay điền |
| 3.2a | 06-m3-pandas-lam-viec-voi-bang-du-lieu-b | groupby: tính theo nhóm | groupby tách tính gộp, sort_values |
| 3.2b | 06-m3-pandas-lam-viec-voi-bang-du-lieu-b-b | merge: ghép hai bảng | merge inner và left, đếm hàng trước và sau, khóa trùng |
| 3.2c | 06-m3-pandas-lam-viec-voi-bang-du-lieu-b-c | Luyện: 5 bài tập Module 3 | slide exercise của m3_exercises.py, chỉ gợi ý |
| 3.3a | 06b-m3-ngay-thang-va-cot-moi | Cột mới, nhiều điều kiện | copy, tạo cột, & và dấu ngoặc, value_counts |
| 3.3b | 06b-m3-ngay-thang-va-cot-moi-b | Ngày tháng | to_datetime, .dt.month, chữ khác ngày thật |
| 3.3c | 06b-m3-ngay-thang-va-cot-moi-c | Tháng nào bán chạy nhất? | agg nhiều phép tính, đọc chuỗi dấu chấm, tình huống nhỏ |
| 4.1a | 07-m4-truc-quan-hoa-chon-dung-bieu-do-a | Biểu đồ đầu tiên | Figure, Axes, biểu đồ cột, biểu đồ đường, 4 dòng |
| 4.1b | 07-m4-truc-quan-hoa-chon-dung-bieu-do-a-b | Histogram: dữ liệu trải thế nào | hist, đếm vào ngăn |
| 4.1c | 07-m4-truc-quan-hoa-chon-dung-bieu-do-a-c | Scatter và box plot | quan hệ hai cột, tứ phân vị, điểm lạ |
| 4.2a | 08-m4-truc-quan-hoa-chon-dung-bieu-do-b | Biểu đồ tự nói được | tiêu đề là câu trả lời, nhãn, đơn vị, savefig |
| 4.2b | 08-m4-truc-quan-hoa-chon-dung-bieu-do-b-b | Trục bị cắt và 5 bài tập | trục cắt làm méo, bài tập Module 4 |
| 5.1a | 09-m5-thong-ke-cho-data-science-a | Trung bình hay trung vị? | trung bình, trung vị, ngoại lai |
| 5.1b | 09-m5-thong-ke-cho-data-science-a-b | Độ lệch chuẩn, tính bằng tay | năm bước, ký hiệu tổng, bài tập 1-2 |
| 5.2a | 09b-m5-mau-va-tong-the | Nếm một muỗng canh | tổng thể, mẫu, ngẫu nhiên, seed, tung xu |
| 5.2b | 09b-m5-mau-va-tong-the-b | Chia n hay n - 1? | mẫu nhỏ trông hẹp hơn, ddof, np.std và pandas .std() |
| 5.3a | 10-m5-thong-ke-cho-data-science-b | Trung bình mẫu biết nhảy | trung bình mẫu dao động, sai số chuẩn |
| 5.3b | 10-m5-thong-ke-cho-data-science-b-b | Khoảng tin cậy 95% | cách tính, nghĩa đúng và nghĩa sai, bài tập 3-4 |
| 5.4a | 10b-m5-p-value | Nếu không có gì khác nhau thì sao? | giả thuyết không, hoán vị, p-value là một phép đếm |
| 5.4b | 10b-m5-p-value-b | Đọc p-value cho đúng | kiểm định t, p nhỏ mà khác biệt nhỏ, viết kết luận, bài tập 5 |
| 6.1a | 11-m6-sql-hoi-co-so-du-lieu-a | Hỏi cơ sở dữ liệu câu đầu tiên | cơ sở dữ liệu, bảng, SELECT, FROM, hàm hoi() |
| 6.1b | 11-m6-sql-hoi-co-so-du-lieu-a-b | Lọc và sắp xếp | WHERE, ORDER BY, LIMIT |
| 6.1c | 11-m6-sql-hoi-co-so-du-lieu-a-c | NULL và COUNT | NULL là không biết, IS NULL, COUNT, bài tập 1-2 |
| 6.2a | 12-m6-sql-hoi-co-so-du-lieu-b | GROUP BY và HAVING | GROUP BY, SUM, HAVING, cạnh bản pandas |
| 6.2b | 12-m6-sql-hoi-co-so-du-lieu-b-b | JOIN: ghép hai bảng | INNER JOIN, LEFT JOIN, bài tập 3-5 |
| 6.3a | 12b-m6-ham-cua-so | Giữ từng dòng, vẫn biết tổng nhóm | SUM OVER PARTITION BY (mở rộng) |
| 6.3b | 12b-m6-ham-cua-so-b | Đánh số trong nhóm | ROW_NUMBER, WITH, thử thách top 3 (mở rộng) |
| 7.1a | 13-m7-eda-va-lam-sach-du-lieu-tu-dau-den-cuoi-a | Khám tổng quát một bảng | câu hỏi trước, kích thước, kiểu cột, ô trống, trùng |
| 7.1b | 13-m7-eda-va-lam-sach-du-lieu-tu-dau-den-cuoi-a-b | Tìm giá trị lạ, viết bệnh án | giá trị cột chữ, min max, phân phối, so với đời thường, bệnh án |
| 7.2a | 14-m7-eda-va-lam-sach-du-lieu-tu-dau-den-cuoi-b | Giá dạng chữ thành số | str.strip, str.replace, astype, ValueError |
| 7.2b | 14-m7-eda-va-lam-sach-du-lieu-tu-dau-den-cuoi-b-b | Trùng, nhãn lệch, số lạ, ô trống | drop_duplicates, str.lower, sửa lỗi gấp mười, điền trung vị, nhật ký |
| 7.2c | 14-m7-eda-va-lam-sach-du-lieu-tu-dau-den-cuoi-b-c | Một hàm làm sạch chạy lại được | thứ tự bước, assert kiểm dữ liệu, 5 bài tập Module 7 |
| 7.3a | 14b-m7-tuong-quan-va-ke-chuyen | Hai cột có đi cùng nhau? | scatter, hệ số tương quan, đường cong |
| 7.3b | 14b-m7-tuong-quan-va-ke-chuyen-b | Tương quan không phải nhân quả | biến thứ ba, kem và đuối nước |
| 7.3c | 14b-m7-tuong-quan-va-ke-chuyen-c | Kể ba phát hiện | số, đơn vị, biểu đồ, giới hạn, báo cáo một trang |
| 8.1a | 15-m8-machine-learning-1-hoi-quy-va-train-test-a | Đoán giá nhà bằng một đường thẳng | machine learning, X và y, y = a*x + b |
| 8.1b | 15-m8-machine-learning-1-hoi-quy-va-train-test-a-b | Đoán sai bao nhiêu? | sai số, MAE, thử nhiều đường giữ đường tốt nhất |
| 8.2a | 16-m8-machine-learning-1-hoi-quy-va-train-test-b | fit và predict | mô hình là đối tượng, fit, predict, coef_, lỗi Expected 2D array |
| 8.2b | 16-m8-machine-learning-1-hoi-quy-va-train-test-b-b | Đề luyện và đề thi | train/test, baseline, random_state, bảng MAE |
| 8.3a | 16b-m8-overfitting | Học vẹt và học hiểu | overfitting, underfitting, bậc 1, 3, 9 |
| 8.3b | 16b-m8-overfitting-b | Thêm đặc trưng, đọc hai con số lỗi | thêm đặc trưng, bảng bốn trường hợp, 5 bài tập Module 8 |
| 9.1a | 17-m9-machine-learning-2-phan-loai-va-danh-gia-a | Đúng 75% mà vô dụng | phân loại, accuracy, lớp hiếm, mô hình lười |
| 9.1b | 17-m9-machine-learning-2-phan-loai-va-danh-gia-a-b | Bốn ô của ma trận nhầm lẫn | đếm bốn ô bằng tay |
| 9.1c | 17-m9-machine-learning-2-phan-loai-va-danh-gia-a-c | Precision và recall | hai câu hỏi, F1, chọn theo cái giá của sai lầm |
| 9.2a | 17b-m9-logistic-va-nguong | Từ điểm số tới xác suất | đường cong S, LogisticRegression, stratify, predict_proba |
| 9.2b | 17b-m9-logistic-va-nguong-b | Ngưỡng là một núm vặn | ngưỡng, đánh đổi, chọn theo chi phí |
| 9.3a | 18-m9-machine-learning-2-phan-loai-va-danh-gia-b | Cây quyết định | chuỗi câu hỏi có/không, max_depth, học vẹt |
| 9.3b | 18-m9-machine-learning-2-phan-loai-va-danh-gia-b-b | Thi năm lần thay vì một lần | k-fold, so sánh mô hình, 5 bài tập Module 9 |
| 10.1a | 19-m10-pipeline-dac-trung-va-ro-ri-du-lieu-a | Rò rỉ: biết trước đáp án | rò rỉ lộ liễu, rò rỉ âm thầm, fit chỉ trên train |
| 10.1b | 19-m10-pipeline-dac-trung-va-ro-ri-du-lieu-a-b | Pipeline: dây chuyền đúng thứ tự | StandardScaler, SimpleImputer, Pipeline |
| 10.2a | 20-m10-pipeline-dac-trung-va-ro-ri-du-lieu-b | Biến chữ thành cột 0/1 | one-hot, vì sao không đánh số 1 2 3 |
| 10.2b | 20-m10-pipeline-dac-trung-va-ro-ri-du-lieu-b-b | ColumnTransformer: hai làn xe | cột số và cột chữ, cross_val_score trên Pipeline, 5 bài tập Module 10 |
| 11.1a | 21-m11-hoc-khong-giam-sat-phan-cum-a | k-means từng bước | không có cột đáp án, khoảng cách, gán và dời tâm |
| 11.1b | 21-m11-hoc-khong-giam-sat-phan-cum-a-b | Mấy cụm là vừa? | inertia, elbow, chuẩn hóa, n_init |
| 11.2a | 22-m11-hoc-khong-giam-sat-phan-cum-b | Một dòng cho mỗi khách | bảng RFM từ ban_hang.csv, chuẩn hóa, phân cụm |
| 11.2b | 22-m11-hoc-khong-giam-sat-phan-cum-b-b | Đặt tên cụm và đề xuất | bảng mô tả cụm, tên, hành động, giới hạn, 5 bài tập Module 11 |
| 12.1a | 23-m12-du-an-cuoi-khoa | Chọn câu hỏi và dữ liệu | câu hỏi tốt và xấu, giấy phép, ý nghĩa cột |
| 12.1b | 23-m12-du-an-cuoi-khoa-b | Làm và trình bày trong 6 bước | kế hoạch, cắt phạm vi, README, 5 slide, tự chấm |

## 3. Shape of a part

8-12 slides (hard maximum 14), about 10 minutes, one idea. Deck `subtitle`: `"Bài M.Ka · Module M"`. Deck `lang`: `vi`. (No `minutes` key in a deck: Aurora rejects it; minutes live in course.json.)

EVERY PART has, in this order:

1. `title`: a question or a promise in plain words.
2. `flashcards` with 1-3 cards about the part just before it (skip in 0.1a).
3. The problem first: one small real-life situation (quán trà sữa, bảng điểm lớp, đơn hàng) the learner cannot solve yet.
4. The words: a `table` titled "Từ mới hôm nay", at most 4 rows, `Từ | Nghĩa bằng lời thường | Ví dụ` (English term in parentheses).
   A practice-only part ("Luyện: ...") skips it.
5. The idea: 3-6 slides, concrete example first, then the rule, then the name. At least one is a picture
   (`diagram`, `analogy`, chart image) or a `trace`.
6. One check in the middle or right after the idea: `quiz` or `predict`. Wrong options are real misconceptions; the explanation
   says why each tempting option is wrong. `predict` shows real captured output.
7. One `exercise` slide "Thử ngay": points at the matching section of the practice notebook ("Phần a" ...) and shows the smallest
   task of it. In "Luyện" parts: the module exercises, one slide each, hints only. NEVER put solution code of an exercise in a
   slide, a note, a notebook or a repo file. (Parts of 0.1 and 12.1: a paper task.)
8. `summary`: 2-4 lines. Notes: "Bạn có thể nghỉ ở đây", what the next part is and why it follows.

ACROSS THE PARTS OF ONE LESSON (put each where it fits best, not in every part):

- at least one `diagram` with `steps: true` titled "Cách hoạt động: ..." or "Mô phỏng các bước: ..." (Mermaid, at most 8 boxes,
  short labels; quote labels that contain parentheses or special characters);
- at least one Mira `trace` (3-5 stops), not needed in 0.1, 0.2 and 12.1. Libraries do not trace well: trace a small pure-Python
  simulation of the idea and say "Mô phỏng bằng Python" in the eyebrow;
- one slide "Lỗi hay gặp": a real captured error message or wrong result, what it means in plain words, what to look at first;
- one `notebook` slide "Chép vào vở" (4-8 lines, at most 18 words each), in the last part;
- one recall slide in the last part (`palace` or `anchors` recall, `match`, `order`, `sort` or `cloze`).

If a part does not fit in 14 slides, it holds two ideas: cut words or move a detail to the notes, do not cram. If you already
wrote a longer deck for the lesson, split it: reuse the slides, add the small opening and closing slides.

Every slide except `section`, `flashcards` and `title` has `source`. Use `Khóa học · <doc>, <section>` for official docs,
`Mở rộng · <doc>` for Wikipedia and other extensions, and say `kết quả chạy thật` or `dữ liệu mô phỏng` where it applies.
Do not invent numbers: every number about data comes from a run. Notes: every content slide has 2-5 full sentences of
teacher talk (what to look at, why, one more example). Notes are where a lost learner recovers: write them generously.

Style: short sentences, everyday words, one idea each. Address the learner as "bạn". Explain a symbol the first time it
appears. Avoid absolute claims ("luôn luôn", "100%", "tuyệt đối"). Decimal numbers in prose use a comma (7,5) and in code a
dot; say so once, in Bài 1.1.

Deck JSON details: quote code with `file` (relative to the deck folder, e.g. `../code/m1_examples.py`) + `lines`; code lines at
most 60 columns, at most 40 in `predict`/`exercise`/`quiz` panes; use `scene: "none"` on busy slides like the existing decks;
icons are `ph:<name>-duotone`. Use `aurora_guide {type}` for the fields of a slide type. Look at
`05-m3-.../deck.json` and `09-m5-.../deck.json` for the house style.

## 4. Practice notebook

One per lesson M.K (not per part) except 0.1 and 12.1: `NB/bai-<M>-<K>.ipynb` (for example `bai-1-3.ipynb`), nbformat 4, valid in Colab
and Jupyter. Divide it with headings "Phần a: <title>", "Phần b: ...", one per part, so the learner does one section right after one
deck and stops. Each section holds the three steps below, small: 1 example, 1-2 blanks, 1 own task. Each section reruns on its own:
it defines the data it needs, so a learner who comes back tomorrow can start there.

- Cell 1 (markdown): title, what to do, how to run a cell (Shift + Enter), "chạy các ô từ trên xuống".
- "Bước 1: Xem": 1-2 complete worked examples to run and read, with comments.
- "Bước 2: Điền chỗ trống": 2-3 cells where `____` (FOUR underscores) must be replaced. The rest of the code is given.
- "Bước 3: Tự làm": 2-3 small tasks with only a comment telling what to do and the variable name to use.
- After each task of steps 2 and 3, a check cell: `assert` with a friendly Vietnamese message that says what to look at, then
  `print("Đúng rồi!")`. For lessons before 1.6 start that cell with the comment `# Ô chấm: chỉ cần chạy, không cần hiểu`.
- Lessons that need a data file: a first code cell looks for the file in `../code/data/`, `data/`, then the current folder,
  and otherwise prints in Vietnamese how to upload it in Colab (biểu tượng thư mục bên trái, kéo file vào).
- No solutions. Outputs empty.
- Verify in the scratch folder, never in the repo: fill in your own answers in a copy, run it top to bottom, all checks pass;
  and check that the unfilled notebook fails with an understandable message, not with a wrong "Đúng rồi!".

## 5. Files: who may touch what

- Never edit, move or delete: `CODE/m1_exercises.py` ... `m6_exercises.py`, `CODE/test_m1_exercises.py` ... `test_m6_exercises.py`,
  `CODE/test.py`, `CODE/test1.py`, `CODE/file.csv`, `CODE/pyproject.toml`, `CODE/uv.lock`, `CODE/.venv`. They hold the learner's own work.
- Never change line numbers in an existing `mN_examples.py`: decks quote it by line. Add new code in the new file named in your
  brief. Comments may be reworded in place if the number of lines stays the same.
- Never edit `course.json`, the course `index.html`, `ROADMAP.md`, `README.md`, anything in `polaris/`, or another agent's
  lessons. Report what you need instead.
- New exercise files (M7-M11): `mN_exercises.py` with docstring + example + `# TODO` + `raise NotImplementedError`, and
  `test_mN_exercises.py`. Prove the tests are passable with your own answers in the scratch folder, then leave the TODO version.
- Data is simulated and says so. `data/nha_dat_tho.csv` (dirty), `data/nha_dat.csv` (clean), `data/khach_roi.csv`,
  `data/ban_hang.csv`, `data/don_hang.csv`, `data/khach_hang.csv` exist; read their generators for the column meanings.
- No git commands that change state. No package installs. No recursive scan of the drive.

## 6. Environment

Windows, Git Bash. Run Python with `PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 python ...` and pytest with `-p no:cacheprovider`.
System Python is 3.11 with numpy 2.2, pandas 2.3, matplotlib 3.10, scikit-learn 1.8. The learner may have pandas 3, where text
columns show dtype `str` instead of `object`: say so in one note where dtypes are shown, and do not make a check depend on it.
Set `random_state`/`seed` so that outputs repeat. Plots in slides: save PNG files to `CODE/hinh/` and reference
`../code/hinh/<name>.png`; titles and labels in Vietnamese; readable at slide size.

Tools: load Aurora and Mira tools with ToolSearch (`select:mcp__aurora-slides__aurora_build,mcp__aurora-slides__aurora_audit,mcp__aurora-slides__aurora_screenshot,mcp__aurora-slides__aurora_guide,mcp__aurora-slides__aurora_search_icons,mcp__mira__mira_guide,mcp__mira__mira_record,mcp__mira__mira_check,mcp__mira__mira_build`).
Write `deck.json` yourself with a small Python script or the Write tool, then `aurora_build { dir }`.
Mira output goes to `CODE/mira/<name>/`; the deck references it as `../code/mira/<name>/index.html`.

## 7. Done when

1. `python <scratch>/kiem_bai.py <dir>` (path in your brief) prints no ERROR for each part of your lessons (pass labels such as `1.3a`, or `1.3` for all its parts).
2. `aurora_build` has no error, `aurora_audit` has no ERROR, and you looked at one contact sheet per lesson.
3. Notebooks were verified with answers and without answers (section 4); new tests were verified the same way.
4. You reread each deck once as the learner of section 1 and fixed every word that no earlier lesson explains.

## 8. Pictures first: exercises a beginner can see

Added after the learner asked that everything they have to do be easy to understand, easy to learn and visual.

**8.1 Every exercise has a picture "Có gì → Cần ra gì".** Tool: `CODE/hinh/ve_de_bai.py` (read its docstrings). One drawing
script per module, `CODE/hinh/de_bai_mN.py`, builds all pictures of that module and inserts them into the notebooks, so a
later change is one rerun. File names: `tn-1-3b.png` ("Thử ngay" of part 1.3b), `bt-1-2.png` (Bài tập 2 of Module 1).
- Show a tiny concrete input (3-4 rows or items, only the columns that matter), what to do in plain words, and the exact
  result. Compute the result by running real code in the script; never type a result by hand.
- Colours carry meaning: xanh = kept or result, vang = look here, xam = dropped, lam/hong = groups.
- The words on the arrow say WHAT to achieve ("giữ ngày từ 30 độ trở lên"), never the function or operator to use.
- A chart exercise shows the target chart (`anh(...)`); a printing exercise shows the screen (`chu(...)`).
- Landscape only: if the tool prints a warning about small text, cut columns or rows.
- Do not reuse the exact data of a check cell or test when seeing the answer would let the learner type it in.

**8.2 Slides.** Every `exercise` slide gets `"image": {"src": "../code/hinh/<name>.png", "alt": "<what is given, what is wanted>"}`
(new field of the exercise type) and a `problem` of at most 30 words, because the picture carries the example. "Thử ngay"
slides show the picture of that part's Bước 3 task.

**8.3 Lesson notebooks.** Every Bước 3 task has its picture right above its code cell, with one sentence saying what to do
(`chen(...)`). Bước 2 gets one when the sentence alone is not enough.

**8.4 One idea picture per part.** Each deck shows its core idea as a real picture before the exercise: a `diagram`, a `trace`,
a chart, or a `split` with an image. A table or bullet list does not count.

**8.5 Module exercise notebook `notebooks/bai-tap-mN.ipynb`.** Goes with exercises 1-5 of Module N, so that the learner needs
no .py file, upload or pytest to practise. First cell: title, "Làm sau khi học xong Module N", how long, how to use, and that each
exercise stands alone. Then for each exercise:
1. `## Bài tập k: <tên>` and one sentence of task, then the picture.
2. `**Nghĩ trước**`: one or two short questions about the picture, answered inside `<details><summary>Xem câu trả lời</summary>`.
3. `**Bước nhỏ 1**`, `**Bước nhỏ 2**`…: one to three small cells on plain variables (not yet a function), each with ONE thing to
   do (a `____` or one line) and its own check cell. Together they walk the road to the exercise on a smaller or different
   case. They must not add up to the finished function: at least one decision (the condition, the order, the edge case, the
   return) is left for step 4.
4. `**Viết hàm**`: the stub with the same name, parameters and docstring as in `mN_exercises.py`, body `# TODO` and
   `raise NotImplementedError("Chưa làm")`.
5. A check cell that covers the same cases as `test_mN_exercises.py`, with a friendly Vietnamese message per case that says what
   is off, not how to write it, then `print("Đúng rồi!")`.
6. `<details><summary>Gợi ý</summary>`: two hints, first a question, then the name of the idea and the part to reread.
Data files: small tables are created inside the notebook; if a file from `code/data/` is needed, say so in the first cell.
Last cell: how many of 5 are right, and one line on running the same checks with pytest for those who want to.
The decks' "Bài tập" slides say: mở **notebooks/bai-tap-mN.ipynb**, mục **Bài tập k** (the `.py` + pytest way is mentioned in the
notes). NEVER put a finished solution in a notebook, slide, note, script or picture. Test your notebook in scratch with your own
answers, then keep only the empty version.

**8.6 Check.** `PYTHONUTF8=1 python <scratchpad>/kiem_hinh.py 1` (module numbers) must print 0 LỖI.

**8.7 No data uploads.** Notebooks that read a CSV carry it inside a hidden cell at the top (`CODE/hinh/nhung_du_lieu.py`:
`python nhung_du_lieu.py bai-tap-m3 don_hang.csv`; run it once per notebook, after the notebook exists). So the learner only opens
the .ipynb and runs the first code cell. No slide, note or notebook text may still ask them to drag a CSV into Colab; when a file is
missing the message is: "Hãy chạy ô chuẩn bị dữ liệu ở đầu sổ, rồi chạy lại ô này." Uploading files stays only in the notes about
the optional pytest way.

**8.8 Shared brief for the picture agents.** `PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1`. S = the scratchpad given in your prompt.
- Print decks with `python <S>/outline.py <dir1>,<dir2> n` from COURSE (part dirs in section 2b).
- Look at your pictures (Read the PNG; contact sheets of several at once) before inserting them: readable, correct, no method given away.
- Edit deck.json with small scripts. Build with `node D:/03_Development_Projects/Slide_Projects/my_projects/aurora_slides_mcp/dist/aurora.mjs build <deck dir>`,
  then `… audit <deck dir>` and `… shot <deck dir> --sheet --out <folder in S>`, and look at the sheets. Use this CLI, not the aurora MCP
  tools: the running MCP server is an older version that rejects the new `image` field.
- Do not touch course.json, the course index.html, polaris/, ve_de_bai.py, nhung_du_lieu.py, other modules, or the learner's files
  (section 5). No git commands that change state. Do not spawn agents.
- Done when: `kiem_hinh.py <modules>` prints 0 LỖI; `kiem_bai.py <parts>` prints 0 ERROR; `chay_nb.py <notebooks>` shows false-ok 0;
  every exercise notebook, filled with your own answers in scratch, passes every check; audits show 0 errors.
