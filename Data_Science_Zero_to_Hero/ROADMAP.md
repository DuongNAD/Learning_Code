# Lộ trình Data Science từ số 0 đến Data Scientist (phiên bản 1.0, cập nhật 2026-11-30)

> Người chưa biết lập trình hay thống kê, sau khóa học, tự làm được trọn vẹn một dự án data science: làm sạch dữ liệu bằng Python, pandas và SQL, mô tả và trực quan hóa, kiểm định giả thuyết đơn giản, xây và đánh giá mô hình bằng scikit-learn, rồi trình bày kết luận rõ ràng.. File: `ROADMAP.md`. Nguồn sự thật (source of truth): Python Tutorial (docs.python.org), NumPy: the absolute basics for beginners (numpy.org), 10 minutes to pandas (pandas.pydata.org), scikit-learn User Guide, OpenIntro Statistics (CC BY-SA).

## Mục lục

- [1. Cách dùng lộ trình này](#1-cách-dùng-lộ-trình-này)
- [2. Bức tranh toàn cảnh](#2-bức-tranh-toàn-cảnh)
- [3. Trạng thái hiện tại và lịch](#3-trạng-thái-hiện-tại-và-lịch)
- [4. Các module](#4-các-module)
- [5. Ôn tập giãn cách và ôn xen kẽ](#5-ôn-tập-giãn-cách-và-ôn-xen-kẽ)
- [6. Dự án tổng hợp](#6-dự-án-tổng-hợp)
- [7. Sổ lỗi và cách hỏi DeepTutor](#7-sổ-lỗi-và-cách-hỏi-deeptutor)
- [8. Tài liệu cũ trong thư mục này](#8-tài-liệu-cũ-trong-thư-mục-này)
- [9. Theo dõi tiến độ](#9-theo-dõi-tiến-độ)
- [10. Nguồn tham khảo](#10-nguồn-tham-khảo)

## 1. Cách dùng lộ trình này

**Nhãn:** **[Khóa học]** có trong video hoặc tài liệu chính thức; **[Mở rộng]** không có trong video, nguồn ngoài đã kiểm tra; **(chưa xác minh)** chưa kiểm chứng được, đừng coi là sự thật.

**Vòng lặp một module:** (1) tự chấm 0-2 từng dòng "Đầu ra"; (2) xem đoạn video/tài liệu, đối chiếu lời tiếng Anh trong transcript; (3) đọc "Kiến thức cốt lõi": mô hình tư duy trước, API sau; (4) predict-then-run (dự đoán rồi mới chạy): ghi dự đoán trước mọi lệnh, chỗ lệch là chỗ đáng học; (5) thực hành 3 tầng trong time box, lên tầng khi đạt DoD (Definition of Done: tiêu chí hoàn thành kiểm tra được); (6) viết câu trả lời rồi mới mở "Đáp án"; câu sai -> Sổ lỗi (mục 7) -> lịch ôn (mục 5).

**Buổi 60 phút:** 0-5 ôn câu đến hạn; 5-15 video/tài liệu; 15-50 thực hành một tầng (kẹt quá 15 phút thì hỏi DeepTutor, mục 7); 50-57 tự kiểm tra, Sổ lỗi; 57-60 ghi điểm dừng và việc kế tiếp. **Buổi 30 phút:** 5 phút ôn + một việc nhỏ (một tài liệu hoặc tầng Khởi động). Buổi lab có thể 90 phút.

## 2. Bức tranh toàn cảnh

### 2.1 Năng lực đầu ra

1. Viết được chương trình Python cơ bản (biến, kiểu dữ liệu, list, dict, if, for, hàm) trong Jupyter hoặc Colab. (Kiểm tra: Tự giải 5 bài tập Python của Module 1 và qua toàn bộ test kèm theo mà không xem lời giải.)
2. Đọc, làm sạch, lọc, gộp và tổng hợp dữ liệu bảng bằng NumPy, pandas và SQL. (Kiểm tra: Trả lời đúng 8/10 câu hỏi phân tích trên một bộ dữ liệu thật bằng pandas, và viết lại 5 câu trong số đó bằng SQL cho cùng kết quả.)
3. Chọn đúng loại biểu đồ và tóm tắt dữ liệu bằng thống kê mô tả, đọc được khoảng tin cậy và p-value. (Kiểm tra: Báo cáo EDA một trang gồm ít nhất 4 biểu đồ có chú thích đúng và một kiểm định giả thuyết được diễn giải đúng.)
4. Xây, đánh giá và cải thiện mô hình hồi quy và phân loại bằng scikit-learn mà không rò rỉ dữ liệu. (Kiểm tra: Notebook dùng Pipeline và cross-validation, báo cáo chỉ số phù hợp với bài toán, và giải thích được mô hình có overfit hay không.)
5. Hoàn thành một dự án data science đầu-cuối và trình bày kết luận cho người không chuyên. (Kiểm tra: Dự án cuối khóa có notebook chạy lại được từ đầu, README nêu câu hỏi, dữ liệu, phương pháp, kết quả và giới hạn.)

### 2.2 Bản đồ module

```mermaid
flowchart TD
    M1["M1 M1 - Nhập môn: Data Science là gì và Python căn bản"] --> M2["M2 M2 - NumPy: tính toán trên cả mảng"]
    M2["M2 M2 - NumPy: tính toán trên cả mảng"] --> M3["M3 M3 - pandas: làm việc với bảng dữ liệu"]
    M3["M3 M3 - pandas: làm việc với bảng dữ liệu"] --> M4["M4 M4 - Trực quan hóa: chọn đúng biểu đồ"]
    M3["M3 M3 - pandas: làm việc với bảng dữ liệu"] --> M5["M5 M5 - Thống kê cho Data Science"]
    M3["M3 M3 - pandas: làm việc với bảng dữ liệu"] --> M6["M6 M6 - SQL: hỏi cơ sở dữ liệu"]
    M4["M4 M4 - Trực quan hóa: chọn đúng biểu đồ"] --> M7["M7 M7 - EDA và làm sạch dữ liệu từ đầu đến cuối"]
    M5["M5 M5 - Thống kê cho Data Science"] --> M7["M7 M7 - EDA và làm sạch dữ liệu từ đầu đến cuối"]
    M7["M7 M7 - EDA và làm sạch dữ liệu từ đầu đến cuối"] --> M8["M8 M8 - Machine Learning 1: hồi quy và train/test"]
    M8["M8 M8 - Machine Learning 1: hồi quy và train/test"] --> M9["M9 M9 - Machine Learning 2: phân loại và đánh giá"]
    M9["M9 M9 - Machine Learning 2: phân loại và đánh giá"] --> M10["M10 M10 - Pipeline, đặc trưng và rò rỉ dữ liệu"]
    M8["M8 M8 - Machine Learning 1: hồi quy và train/test"] --> M11["M11 M11 - Học không giám sát: phân cụm"]
```

### 2.3 Kiến thức nền cần có

Không cần biết lập trình hay thống kê. Chỉ cần biết dùng máy tính, trình duyệt, có tài khoản Google để dùng Colab (hoặc cài Python và Jupyter), và toán phổ thông: cộng trừ nhân chia, phần trăm, trung bình cộng.

**Tự kiểm tra nhanh** (sai từ 2 câu thì ôn nền trước khi vào M1)
1. Trung bình cộng của 4, 6, 8 là bao nhiêu?
2. 20% của 150 là bao nhiêu?
3. Bạn mở được colab.research.google.com và tạo một notebook mới chưa?

<details><summary>Đáp án</summary>

1. 6
2. 30
3. Nếu được thì bắt đầu ngay; nếu chưa, làm bước này trước buổi 1.

</details>

### 2.4 Ngân sách thời gian

Khóa học ước lượng tổng cộng khoảng 45 giờ học. Với nhịp độ 4 giờ/tuần, lộ trình kéo dài khoảng 12 tuần. 11 module (45 giờ) cộng dự án cuối khóa (6 giờ), khoảng 13 tuần nếu học 4 giờ/tuần. Học ít giờ hơn thì giãn lịch, không bỏ bài.

## 3. Trạng thái hiện tại và lịch

### 3.1 Bạn đang ở đây

Khóa sẵn sàng: lộ trình đầy đủ và slide HTML cho Module 1. Các module sau có đề cương và bài tập, slide làm từng đợt.

### 3.2 Lịch theo tuần

| Tuần | Buổi | Module | Sản phẩm / DoD | Hạn |
|---|---|---|---|---|
| 1 | Buổi A 60 phút + Buổi B 60 phút + Buổi C 90 phút | M1 | 5 bài tập Python của Module 1 qua test | 2026-12-27 |

## 4. Các module

### Module M1 - M1 - Nhập môn: Data Science là gì và Python căn bản (ước lượng: 5 giờ)

**Vì sao học:** Mọi công việc data science đều viết bằng code. Hiểu nghề này làm gì và nắm chắc vài viên gạch Python đầu tiên (biến, kiểu dữ liệu, list, dict, if, for, hàm) là đủ để đi hết phần còn lại của khóa.

**Đầu ra (làm được sau module):**
- [O1] Giải thích được data science làm gì và đi qua những pha nào, rồi tạo và chạy được một notebook Colab.
- [O1] Viết được hàm Python nhỏ dùng biến, list, dict, if và for để xử lý một danh sách dữ liệu.

**Kiến thức cốt lõi**
- **[Mở rộng]** Data science rút tri thức từ dữ liệu để giải quyết vấn đề thật: chuẩn bị dữ liệu, đặt bài toán, phân tích, tóm tắt.
- **[Mở rộng]** Một dự án đi qua các pha CRISP-DM và thường phải quay vòng lại.
- **[Mở rộng]** Notebook là chuỗi ô code và ô chữ chạy trên trình duyệt, lưu thành file .ipynb.
- **[Khóa học]** Biến được gán bằng =; chú thích bắt đầu bằng #; số có kiểu int và float, chuỗi có kiểu str và đánh chỉ số từ `0`.
- **[Khóa học]** List gom nhiều giá trị trong ngoặc vuông và sửa được; dict lưu cặp khóa: giá trị với khóa không trùng.
- **[Khóa học]** if/elif/else chọn nhánh; for duyệt từng phần tử theo thứ tự; range() không gồm điểm kết thúc; thụt lề gom lệnh thành khối.
- **[Khóa học]** def định nghĩa hàm với tên, tham số, thân thụt lề và docstring.

**Hiểu lầm và lỗi hay gặp:**
- "7 / 2 trong Python cho ra 3." -> Phép / cho ra float (3.5); muốn lấy phần nguyên thì dùng //.
- "range(1, 5) cho ra 1, 2, 3, 4, 5." -> Điểm kết thúc không nằm trong dãy: range(1, 5) cho 1, 2, 3, 4.
- "Thụt lề chỉ để code đẹp." -> Trong Python thụt lề quyết định lệnh nào thuộc vòng lặp hay hàm; thụt sai là chương trình chạy sai hoặc báo lỗi.

**Tài liệu**
- Slide bài 1a và 1b của khóa (70 phút) - Học theo slide, làm hết các câu dự đoán trong slide
- [The Python Tutorial - Ch. 3 An Informal Introduction](https://docs.python.org/3/tutorial/introduction.html) (30 phút) - Đọc 3.1.1 Numbers, 3.1.2 Text, 3.1.3 Lists, gõ lại ví dụ vào Colab
- [The Python Tutorial - Ch. 4.1 đến 4.3 và 4.8](https://docs.python.org/3/tutorial/controlflow.html) (30 phút) - if, for, range, def
- [The Python Tutorial - Ch. 5.5 Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) (10 phút) - Cặp khóa và giá trị

**Thực hành**
- Khởi động (20 phút): Trong Colab, trước khi chạy, ghi dự đoán kết quả và kiểu của: 7 / 2, 7 // 2, 'data' + 'science', 'data'[0], list(range(3)). Rồi chạy và so.. DoD: Bảng dự đoán và kết quả thật; mỗi chỗ đoán sai ghi một dòng vào Sổ lỗi..
- Cốt lõi (120 phút): Làm 5 bài trong 05_Slides/data-science-zero-to-hero/code/m1_exercises.py (đếm điểm đạt, tính trung bình, phân loại điểm, đếm tần suất bằng dict, lọc theo điều kiện) và chạy test_m1_exercises.py.. DoD: Cả 5 bài qua test mà không xem lời giải..
- Thử thách (40 phút): Viết hàm tom_tat(diem) nhận một list điểm và trả về dict gồm số lượng, nhỏ nhất, lớn nhất, trung bình và số người đạt, không dùng min, max, sum có sẵn.. DoD: Kết quả khớp với khi dùng min, max, sum trên 3 bộ dữ liệu tự chọn, kể cả list một phần tử..

**Tự kiểm tra**
1. (Dự đoán) Chạy `x = 10; x = x + 5; print(x / 5)` in ra gì?
2. (Dự đoán) for i in range(2, 6): print(i) in ra những số nào?
3. (Giải thích) Khi nào nên dùng dict thay vì list?
4. (Nhớ) Kể tên các pha của CRISP-DM.
5. (Áp dụng) Viết hàm binh_phuong(n) trả về n nhân n. Dòng nào phải thụt lề?

<details><summary>Đáp án</summary>

1. 3.0, vì x thành 15 và phép / cho ra float.
2. 2, 3, 4, 5. Điểm kết thúc 6 không nằm trong dãy.
3. Khi cần tra cứu giá trị theo một khóa có ý nghĩa (tên, mã) thay vì theo vị trí; ví dụ đếm số lần xuất hiện của từng loại.
4. Hiểu bài toán kinh doanh, hiểu dữ liệu, chuẩn bị dữ liệu, mô hình hóa, đánh giá, triển khai.
5. def binh_phuong(n): ... dòng return n * n nằm trong thân hàm nên phải thụt lề.

</details>

**Checkpoint:** [ ] 5 bài tập M1 qua test; [ ] Đạt ít nhất 4/5 câu tự kiểm tra không mở tài liệu

### Module M2 - M2 - NumPy: tính toán trên cả mảng (ước lượng: 3 giờ)

**Vì sao học:** Dữ liệu thường là hàng nghìn con số. NumPy tính cả mảng một lần thay vì từng số bằng vòng lặp, và là nền của pandas và scikit-learn.

**Đầu ra (làm được sau module):**
- [O2] Tạo, cắt và tính toán trên mảng NumPy một và hai chiều.
- [O2] Thay một vòng for bằng phép tính trên mảng và giải thích broadcasting.

**Kiến thức cốt lõi**
- **[Khóa học]** Mảng NumPy cùng kiểu, dạng chữ nhật, nên nhanh và gọn hơn list.
- **[Khóa học]** Broadcasting cho phép tính giữa mảng và số, hoặc hai mảng khác kích thước, không cần vòng lặp.

**Hiểu lầm và lỗi hay gặp:**
- "Mảng NumPy giống hệt list nên cộng hai mảng sẽ nối chúng lại." -> Với mảng, + cộng từng cặp phần tử; muốn nối thì dùng np.concatenate.

**Tài liệu**
- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) (60 phút) - Các mục tới Broadcasting

**Thực hành**
- Khởi động (10 phút): Dự đoán kết quả của [1, 2] + [3, 4] và np.array([1, 2]) + np.array([3, 4]) trước khi chạy.. DoD: Hai dự đoán ghi trước và giải thích được khác biệt..
- Cốt lõi (80 phút): Đổi một mảng nhiệt độ độ C sang độ F, lọc ngày nóng, tính trung bình theo tuần trên mảng hai chiều, chỉ dùng phép tính mảng.. DoD: Kết quả khớp bản viết bằng vòng for và không có vòng for nào trong bản NumPy..
- Thử thách (30 phút): Đo thời gian tính bình phương của một triệu số bằng vòng for và bằng NumPy.. DoD: Bảng thời gian hai cách và một câu giải thích..

**Tự kiểm tra**
1. (Dự đoán) np.array([1, 2, 3]) * 2 cho ra gì?
2. (Giải thích) Vì sao mảng NumPy nhanh hơn list?
3. (Nhớ) Shape của np.zeros((3, 4)) là gì?
4. (Áp dụng) Chuyển mảng giá USD sang VND bằng một dòng.

<details><summary>Đáp án</summary>

1. array([2, 4, 6]).
2. Các phần tử cùng kiểu và xếp liền nhau nên phép tính chạy trên cả khối bằng code đã biên dịch.
3. (3, 4): 3 hàng, 4 cột.
4. gia_vnd = gia_usd * ty_gia, broadcasting nhân từng phần tử với tỉ giá.

</details>

**Checkpoint:** [ ] Bài Cốt lõi không dùng vòng for; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M3 - M3 - pandas: làm việc với bảng dữ liệu (ước lượng: 5 giờ)

**Vì sao học:** Phần lớn dữ liệu ngoài đời là bảng. pandas là công cụ hằng ngày để đọc, lọc, làm sạch và tổng hợp bảng.

**Đầu ra (làm được sau module):**
- [O2] Đọc CSV, chọn cột, lọc hàng, sắp xếp, xử lý giá trị thiếu.
- [O2] Tổng hợp bằng groupby và gộp hai bảng bằng merge.

**Kiến thức cốt lõi**
- **[Khóa học]** DataFrame là bảng hai chiều có hàng và cột; read_csv đọc file thành DataFrame.
- **[Khóa học]** groupby = tách nhóm, áp hàm, gộp kết quả.
- **[Khóa học]** isna/notna phát hiện, dropna bỏ, fillna điền giá trị thiếu.

**Hiểu lầm và lỗi hay gặp:**
- "dropna() là cách đúng để xử lý mọi giá trị thiếu." -> Bỏ hàng có thể mất nhiều dữ liệu hoặc làm lệch kết quả; xem tỉ lệ thiếu và lý do thiếu trước khi chọn bỏ hay điền.

**Tài liệu**
- [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) (60 phút) - Gõ lại toàn bộ ví dụ
- [Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) (30 phút) - Phát hiện, bỏ và điền

**Thực hành**
- Khởi động (20 phút): Đọc một CSV nhỏ, xem head(), shape, dtypes, describe(); dự đoán shape trước khi in.. DoD: Dự đoán shape và kiểu từng cột ghi trước khi chạy..
- Cốt lõi (150 phút): Trả lời 10 câu hỏi trên một bộ dữ liệu bán hàng mở (doanh thu theo tháng, sản phẩm bán chạy, khách hàng mua nhiều nhất...) bằng pandas.. DoD: Đúng ít nhất 8/10 câu so với đáp án kèm theo..
- Thử thách (60 phút): Gộp bảng đơn hàng với bảng khách hàng, tìm doanh thu theo thành phố và giải thích các hàng bị mất sau khi gộp.. DoD: Bảng kết quả và giải thích số hàng trước và sau merge..

**Tự kiểm tra**
1. (Dự đoán) df[df['tuoi'] > 30] trả về gì?
2. (Nhớ) Ba bước của groupby là gì?
3. (Giải thích) Khi nào nên điền giá trị thiếu thay vì bỏ hàng?
4. (Áp dụng) Tính doanh thu trung bình theo từng danh mục.

<details><summary>Đáp án</summary>

1. Một DataFrame chỉ gồm các hàng có tuổi lớn hơn 30.
2. Tách nhóm, áp hàm cho từng nhóm, gộp kết quả.
3. Khi bỏ sẽ mất nhiều dữ liệu hoặc phần thiếu không ngẫu nhiên, và có cách điền hợp lý (trung vị, giá trị mặc định có ý nghĩa).
4. df.groupby('danh_muc')['doanh_thu'].mean()

</details>

**Checkpoint:** [ ] Đúng ít nhất 8/10 câu phần Cốt lõi; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M4 - M4 - Trực quan hóa: chọn đúng biểu đồ (ước lượng: 3 giờ)

**Vì sao học:** Một biểu đồ đúng cho thấy điều mà bảng số che mất, và là cách nhanh nhất để thuyết phục người không chuyên.

**Đầu ra (làm được sau module):**
- [O3] Vẽ histogram, bar, line, scatter, box bằng Matplotlib với tiêu đề, nhãn trục, đơn vị.
- [O3] Chọn loại biểu đồ theo câu hỏi: phân phối, so sánh, xu hướng hay quan hệ.

**Kiến thức cốt lõi**
- **[Khóa học]** Matplotlib vẽ trên Figure chứa các Axes; tạo bằng pyplot.subplots.

**Hiểu lầm và lỗi hay gặp:**
- "Biểu đồ tròn phù hợp để so sánh nhiều nhóm." -> Mắt người so độ dài tốt hơn góc; với nhiều nhóm hãy dùng bar chart sắp xếp theo giá trị.

**Tài liệu**
- [Matplotlib Quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html) (45 phút) - Figure, Axes, các kiểu vẽ cơ bản

**Thực hành**
- Khởi động (15 phút): Cho 4 câu hỏi, chọn loại biểu đồ cho từng câu trước khi vẽ.. DoD: 4 lựa chọn có lý do..
- Cốt lõi (90 phút): Vẽ 5 biểu đồ cho bộ dữ liệu bán hàng ở M3, mỗi biểu đồ trả lời một câu hỏi.. DoD: Mỗi biểu đồ có tiêu đề là câu trả lời, nhãn trục và đơn vị..
- Thử thách (45 phút): Lấy một biểu đồ gây hiểu lầm trên báo và vẽ lại cho đúng.. DoD: Hai bản trước và sau, kèm 3 điểm đã sửa..

**Tự kiểm tra**
1. (Áp dụng) Muốn xem phân phối chiều cao của 1000 người, dùng biểu đồ gì?
2. (Giải thích) Figure và Axes khác nhau thế nào?
3. (Dự đoán) fig, ax = plt.subplots(1, 2) tạo bao nhiêu vùng vẽ?
4. (Nhớ) Biểu đồ nào cho quan hệ giữa hai biến số?

<details><summary>Đáp án</summary>

1. Histogram (hoặc box plot).
2. Figure là cả khung hình; Axes là một vùng vẽ có hệ trục bên trong nó.
3. Hai Axes cạnh nhau trên một hàng.
4. Scatter plot.

</details>

**Checkpoint:** [ ] 5 biểu đồ đạt DoD; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M5 - M5 - Thống kê cho Data Science (ước lượng: 5 giờ)

**Vì sao học:** Thống kê giúp phân biệt một khác biệt thật với may rủi, và nói được một con số chắc chắn đến đâu.

**Đầu ra (làm được sau module):**
- [O3] Tính và diễn giải trung bình, trung vị, độ lệch chuẩn.
- [O3] Đọc đúng khoảng tin cậy và p-value của một kiểm định đơn giản.

**Kiến thức cốt lõi**
- **[Mở rộng]** Độ lệch chuẩn đo độ phân tán quanh trung bình, là căn bậc hai của phương sai và cùng đơn vị với dữ liệu.
- **[Mở rộng]** Mức tin cậy nói về tỉ lệ các khoảng chứa tham số khi lặp lại việc lấy mẫu, không phải xác suất cho một khoảng cụ thể.
- **[Mở rộng]** p-value là xác suất gặp kết quả cực đoan như vậy nếu giả thuyết không đúng; nó không đo xác suất giả thuyết đúng hay độ lớn hiệu ứng.

**Hiểu lầm và lỗi hay gặp:**
- "p-value nhỏ nghĩa là hiệu ứng lớn và quan trọng." -> p-value không đo độ lớn hiệu ứng; hãy báo cáo thêm chênh lệch thật và khoảng tin cậy của nó.

**Tài liệu**
- [Wikipedia: Standard deviation (phần đầu)](https://en.wikipedia.org/wiki/Standard_deviation) (20 phút) - Định nghĩa và ví dụ
- [Wikipedia: Confidence interval (phần đầu)](https://en.wikipedia.org/wiki/Confidence_interval) (25 phút) - Cách hiểu đúng và hiểu sai
- [Wikipedia: p-value (phần đầu)](https://en.wikipedia.org/wiki/P-value) (25 phút) - Định nghĩa và tuyên bố của ASA

**Thực hành**
- Khởi động (20 phút): Tính tay trung bình, trung vị và độ lệch chuẩn của [2, 4, 4, 4, 5, 5, 7, 9], rồi kiểm bằng NumPy.. DoD: Số tính tay khớp NumPy (ghi rõ dùng ddof nào)..
- Cốt lõi (150 phút): Mô phỏng tung đồng xu bằng NumPy để thấy trung bình mẫu dao động; tính khoảng tin cậy cho trung bình một cột dữ liệu thật và làm một kiểm định t so sánh hai nhóm.. DoD: Notebook có đồ thị mô phỏng, khoảng tin cậy và một đoạn diễn giải p-value không mắc hiểu lầm ở mục Hiểu lầm..
- Thử thách (60 phút): Lặp lại 1000 lần việc lấy mẫu và tính khoảng tin cậy 95% từ một tổng thể biết trước; đếm bao nhiêu khoảng chứa trung bình thật.. DoD: Tỉ lệ đếm được và giải thích liên hệ với nghĩa của mức tin cậy..

**Tự kiểm tra**
1. (Giải thích) Hai lớp có cùng điểm trung bình, lớp A độ lệch chuẩn nhỏ hơn. Điều đó nói gì?
2. (Giải thích) Câu "có 95% xác suất trung bình thật nằm trong khoảng [4.1; 5.3]" đúng hay sai?
3. (Dự đoán) np.std([1, 1, 1]) bằng bao nhiêu?
4. (Nhớ) Giả thuyết không (H0) trong kiểm định so sánh hai nhóm thường là gì?

<details><summary>Đáp án</summary>

1. Điểm lớp A sát trung bình hơn, đồng đều hơn.
2. Sai theo cách hiểu tần suất: 95% là tỉ lệ các khoảng chứa tham số khi lặp lại việc lấy mẫu.
3. 0.0, vì không có phân tán.
4. Hai nhóm có cùng trung bình, không có khác biệt.

</details>

**Checkpoint:** [ ] Notebook Cốt lõi đạt DoD; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M6 - M6 - SQL: hỏi cơ sở dữ liệu (ước lượng: 4 giờ)

**Vì sao học:** Dữ liệu doanh nghiệp nằm trong cơ sở dữ liệu. SQL là kỹ năng gần như mọi tin tuyển data đều yêu cầu.

**Đầu ra (làm được sau module):**
- [O2] Viết SELECT với WHERE, ORDER BY, GROUP BY, HAVING và JOIN.
- [O2] Viết lại một phân tích pandas bằng SQL và so kết quả.

**Kiến thức cốt lõi**
- **[Khóa học]** WHERE xét từng hàng và chỉ giữ hàng cho kết quả đúng; hàng cho sai hoặc NULL bị loại.

**Hiểu lầm và lỗi hay gặp:**
- "WHERE cot = NULL tìm được các hàng thiếu giá trị." -> So sánh với NULL cho NULL nên hàng bị loại; dùng WHERE cot IS NULL.

**Tài liệu**
- [SQLite - SELECT](https://www.sqlite.org/lang_select.html) (40 phút) - Mục 2.3 WHERE, GROUP BY, ORDER BY

**Thực hành**
- Khởi động (20 phút): Nạp DataFrame ở M3 vào SQLite bằng df.to_sql và chạy SELECT * ... LIMIT 5.. DoD: Truy vấn chạy được trong notebook..
- Cốt lõi (120 phút): Viết lại 5 câu hỏi của M3 bằng SQL và so với kết quả pandas.. DoD: Cả 5 câu cho kết quả giống pandas..
- Thử thách (60 phút): Viết truy vấn tìm top 3 sản phẩm mỗi tháng bằng hàm cửa sổ (window function).. DoD: Kết quả khớp cách làm bằng pandas..

**Tự kiểm tra**
1. (Dự đoán) SELECT COUNT(*) FROM don_hang WHERE gia > 100 trả về gì?
2. (Giải thích) WHERE và HAVING khác nhau thế nào?
3. (Áp dụng) Câu SQL tương đương df.groupby('thanh_pho')['doanh_thu'].sum()?
4. (Nhớ) INNER JOIN giữ lại những hàng nào?

<details><summary>Đáp án</summary>

1. Số đơn hàng có giá lớn hơn 100; hàng có giá NULL không được tính.
2. WHERE lọc hàng trước khi nhóm; HAVING lọc nhóm sau GROUP BY.
3. SELECT thanh_pho, SUM(doanh_thu) FROM bang GROUP BY thanh_pho;
4. Những hàng có khóa khớp ở cả hai bảng.

</details>

**Checkpoint:** [ ] 5 câu SQL khớp pandas; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M7 - M7 - EDA và làm sạch dữ liệu từ đầu đến cuối (ước lượng: 4 giờ)

**Vì sao học:** Phần lớn thời gian của một dự án nằm ở hiểu và chuẩn bị dữ liệu. Làm tốt bước này thì mô hình mới đáng tin.

**Đầu ra (làm được sau module):**
- [O3] Viết báo cáo EDA một trang với biểu đồ và thống kê mô tả.
- [O5] Trình bày 3 phát hiện cho người không chuyên, nêu rõ giới hạn của dữ liệu.

**Kiến thức cốt lõi**
- **[Mở rộng]** EDA thuộc pha hiểu và chuẩn bị dữ liệu của CRISP-DM, và thường phải quay lại nhiều lần.
- **[Khóa học]** Kiểm tra và xử lý giá trị thiếu, xem phân tán của từng biến trước khi kết luận.

**Hiểu lầm và lỗi hay gặp:**
- "Tương quan cao nghĩa là biến này gây ra biến kia." -> Tương quan chỉ cho thấy cùng biến động; có thể do biến thứ ba hoặc trùng hợp. Muốn nói nhân quả cần thí nghiệm hoặc thiết kế phù hợp.

**Tài liệu**
- [Wikipedia: CRISP-DM](https://en.wikipedia.org/wiki/Cross-industry_standard_process_for_data_mining) (15 phút) - Ôn lại các pha
- [Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) (15 phút) - Ôn lại

**Thực hành**
- Khởi động (15 phút): Viết danh sách 10 câu hỏi EDA cho một bộ dữ liệu mới trước khi mở nó.. DoD: 10 câu hỏi cụ thể, đo được..
- Cốt lõi (150 phút): Làm EDA đầy đủ trên một bộ dữ liệu mở (ví dụ giá nhà): kiểm tra kiểu, thiếu, trùng, ngoại lai; phân phối từng biến; quan hệ với biến mục tiêu.. DoD: Báo cáo một trang có ít nhất 4 biểu đồ có chú thích và danh sách các bước làm sạch đã làm..
- Thử thách (60 phút): Viết hàm làm sạch dùng lại được cho bộ dữ liệu trên và kiểm bằng assert.. DoD: Chạy lại từ file gốc cho đúng kết quả, các assert đều qua..

**Tự kiểm tra**
1. (Giải thích) Bạn thấy cột tuổi có giá trị 250. Làm gì trước khi xóa?
2. (Dự đoán) df.duplicated().sum() trả về gì?
3. (Nhớ) EDA thuộc những pha nào của CRISP-DM?
4. (Áp dụng) Doanh số kem và số vụ đuối nước cùng tăng vào mùa hè. Kết luận gì?

<details><summary>Đáp án</summary>

1. Tìm nguồn gốc: lỗi nhập, đơn vị khác hay mã đặc biệt; ghi lại quyết định và lý do.
2. Số hàng trùng lặp hoàn toàn với một hàng trước đó.
3. Hiểu dữ liệu và chuẩn bị dữ liệu.
4. Chỉ là tương quan; biến thứ ba là thời tiết nóng, không phải kem gây đuối nước.

</details>

**Checkpoint:** [ ] Báo cáo EDA một trang đạt DoD; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M8 - M8 - Machine Learning 1: hồi quy và train/test (ước lượng: 4 giờ)

**Vì sao học:** Machine learning dùng dữ liệu cũ để dự đoán trường hợp mới. Bắt đầu từ hồi quy tuyến tính và cách đánh giá trung thực.

**Đầu ra (làm được sau module):**
- [O4] Huấn luyện hồi quy tuyến tính bằng scikit-learn và đánh giá trên tập test.
- [O4] Giải thích vì sao không đánh giá trên chính dữ liệu huấn luyện.

**Kiến thức cốt lõi**
- **[Khóa học]** Mô hình scikit-learn là estimator, học từ dữ liệu bằng fit rồi dự đoán bằng predict.
- **[Khóa học]** Kiểm tra trên chính dữ liệu đã học là sai phương pháp; cần giữ riêng tập test.

**Hiểu lầm và lỗi hay gặp:**
- "Điểm trên dữ liệu huấn luyện cao là mô hình tốt." -> Mô hình có thể chỉ nhớ dữ liệu; đánh giá trên tập test chưa từng thấy.

**Tài liệu**
- [scikit-learn Getting Started](https://scikit-learn.org/stable/getting_started.html) (30 phút) - fit, predict, pipeline
- [Cross-validation - phần mở đầu](https://scikit-learn.org/stable/modules/cross_validation.html) (20 phút) - train_test_split

**Thực hành**
- Khởi động (10 phút): Dự đoán shape của X_train, X_test sau train_test_split với test_size=0.2 trên 1000 hàng, 5 cột.. DoD: Dự đoán ghi trước và khớp kết quả..
- Cốt lõi (120 phút): Dự đoán giá nhà bằng LinearRegression trên dữ liệu M7; so với mô hình luôn đoán trung bình (baseline) bằng MAE trên tập test.. DoD: Bảng MAE của baseline và mô hình, giải thích ý nghĩa MAE bằng đơn vị tiền..
- Thử thách (60 phút): Thêm biến bình phương của diện tích và so sánh lỗi train và test.. DoD: Bảng lỗi train và test của hai mô hình kèm nhận xét..

**Tự kiểm tra**
1. (Nhớ) model.fit(X_train, y_train) làm gì?
2. (Giải thích) Vì sao cần baseline?
3. (Dự đoán) train_test_split 1000 hàng với test_size=0.2 cho bao nhiêu hàng test?
4. (Áp dụng) MAE bằng 50 triệu đồng nghĩa là gì?

<details><summary>Đáp án</summary>

1. Học tham số của mô hình từ dữ liệu huấn luyện.
2. Để biết mô hình có thực sự tốt hơn cách đoán đơn giản nhất hay không.
3. 200 hàng.
4. Trung bình mỗi dự đoán lệch khoảng 50 triệu đồng so với giá thật.

</details>

**Checkpoint:** [ ] Bảng MAE baseline và mô hình; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M9 - M9 - Machine Learning 2: phân loại và đánh giá (ước lượng: 5 giờ)

**Vì sao học:** Nhiều bài toán thật là có hay không: khách có rời đi, giao dịch có gian lận. Chọn sai chỉ số thì một mô hình vô dụng vẫn trông rất tốt.

**Đầu ra (làm được sau module):**
- [O4] Huấn luyện logistic regression và cây quyết định, đánh giá bằng precision, recall và cross-validation.
- [O4] Chọn chỉ số theo chi phí của từng loại sai.

**Kiến thức cốt lõi**
- **[Khóa học]** k-fold cross-validation huấn luyện trên k-1 phần, đánh giá trên phần còn lại và lấy trung bình; vẫn giữ tập test cuối.
- **[Khóa học]** Precision: không báo nhầm mẫu âm thành dương; recall: tìm đủ mẫu dương.
- **[Mở rộng]** Overfitting dự đoán kém trên dữ liệu mới; underfitting không nắm được cấu trúc dữ liệu.

**Hiểu lầm và lỗi hay gặp:**
- "Accuracy cao là đủ để tin mô hình phân loại." -> Khi lớp dương hiếm (ví dụ gian lận), mô hình đoán toàn âm vẫn có accuracy cao; xem thêm precision và recall.

**Tài liệu**
- [Cross-validation - k-fold](https://scikit-learn.org/stable/modules/cross_validation.html) (30 phút) - Mục 3.1 và 3.1.1
- [Metrics - Precision, recall and F-measures](https://scikit-learn.org/stable/modules/model_evaluation.html#precision-recall-and-f-measures) (30 phút) - Định nghĩa và ví dụ

**Thực hành**
- Khởi động (20 phút): Từ một confusion matrix cho sẵn, tính tay accuracy, precision, recall.. DoD: Ba con số khớp sklearn.metrics..
- Cốt lõi (150 phút): Dự đoán khách hàng rời bỏ trên một bộ dữ liệu mở bằng logistic regression và cây quyết định, so sánh bằng 5-fold cross-validation.. DoD: Bảng precision, recall, F1 trung bình và độ lệch chuẩn qua các fold, kèm lựa chọn mô hình có lý do..
- Thử thách (60 phút): Đổi ngưỡng xác suất của logistic regression và vẽ precision, recall theo ngưỡng.. DoD: Biểu đồ và ngưỡng được chọn theo một giả định chi phí ghi rõ..

**Tự kiểm tra**
1. (Dự đoán) 99% giao dịch là hợp lệ. Mô hình đoán mọi giao dịch là hợp lệ có accuracy bao nhiêu, recall lớp gian lận bao nhiêu?
2. (Áp dụng) Bài toán sàng lọc bệnh nên ưu tiên precision hay recall?
3. (Nhớ) Mô tả 5-fold cross-validation.
4. (Giải thích) Lỗi train rất thấp, lỗi test cao. Đó là gì?

<details><summary>Đáp án</summary>

1. Accuracy khoảng 99%, recall lớp gian lận bằng 0.
2. Recall, vì bỏ sót người bệnh tốn kém hơn báo nhầm rồi kiểm tra lại.
3. Chia tập train thành 5 phần; 5 lượt, mỗi lượt học trên 4 phần và đánh giá trên phần còn lại; lấy trung bình.
4. Overfitting: mô hình khớp quá sát dữ liệu huấn luyện.

</details>

**Checkpoint:** [ ] Bảng so sánh hai mô hình qua cross-validation; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M10 - M10 - Pipeline, đặc trưng và rò rỉ dữ liệu (ước lượng: 4 giờ)

**Vì sao học:** Mô hình tốt trên notebook nhưng tệ ngoài đời thường do rò rỉ dữ liệu hoặc tiền xử lý không nhất quán. Pipeline giải quyết cả hai.

**Đầu ra (làm được sau module):**
- [O4] Gom tiền xử lý và mô hình vào một Pipeline với ColumnTransformer.
- [O4] Phát hiện và sửa một lỗi rò rỉ dữ liệu.

**Kiến thức cốt lõi**
- **[Khóa học]** Rò rỉ dữ liệu làm đánh giá quá lạc quan; quy tắc: không gọi fit trên dữ liệu test.
- **[Khóa học]** Pipeline nối tiền xử lý và mô hình dự đoán thành một khối.
- **[Mở rộng]** Cân bằng giữa overfitting và underfitting khi thêm đặc trưng.

**Hiểu lầm và lỗi hay gặp:**
- "Chuẩn hóa cả bộ dữ liệu rồi mới chia train/test cũng không sao." -> Khi đó trung bình và độ lệch chuẩn của tập test lọt vào quá trình huấn luyện; fit bộ chuẩn hóa chỉ trên train, tốt nhất là trong Pipeline.

**Tài liệu**
- [Common pitfalls - Data leakage](https://scikit-learn.org/stable/common_pitfalls.html) (40 phút) - Mục 12.1 và 12.2
- [Getting Started - Pipelines](https://scikit-learn.org/stable/getting_started.html) (20 phút) - Transformers and pre-processors, Pipelines

**Thực hành**
- Khởi động (15 phút): Đọc một đoạn code có rò rỉ dữ liệu và chỉ ra dòng gây lỗi trước khi chạy.. DoD: Chỉ đúng dòng và giải thích..
- Cốt lõi (120 phút): Viết lại bài M9 bằng Pipeline + ColumnTransformer (điền thiếu, one-hot, chuẩn hóa) và cross_val_score.. DoD: Không còn bước nào fit ngoài Pipeline; điểm cross-validation được báo cáo..
- Thử thách (45 phút): Tạo cố ý một cột rò rỉ (ví dụ biến chỉ có sau khi khách đã rời bỏ) và cho thấy điểm trở nên quá đẹp.. DoD: Hai bảng điểm có và không có cột đó, kèm giải thích..

**Tự kiểm tra**
1. (Giải thích) scaler.fit_transform(X) trên cả bộ dữ liệu rồi mới chia train/test. Vấn đề là gì?
2. (Dự đoán) Trong Pipeline([('scaler', ...), ('model', ...)]), gọi pipe.fit(X_train, y_train) thì scaler được fit trên dữ liệu nào?
3. (Nhớ) Một pipeline thường gồm những phần nào?
4. (Áp dụng) Cột "ngày hủy hợp đồng" có nên dùng để dự đoán khách rời bỏ không?

<details><summary>Đáp án</summary>

1. Thống kê của tập test đã lọt vào bước huấn luyện, đánh giá quá lạc quan.
2. Chỉ trên X_train.
3. Các bước tiền xử lý rồi một mô hình dự đoán cuối.
4. Không; thông tin này chỉ có sau khi khách đã rời bỏ, dùng sẽ gây rò rỉ.

</details>

**Checkpoint:** [ ] Pipeline hoàn chỉnh không còn fit ngoài; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M11 - M11 - Học không giám sát: phân cụm (ước lượng: 3 giờ)

**Vì sao học:** Khi không có nhãn, phân cụm giúp tìm nhóm khách hàng hay sản phẩm giống nhau để hành động khác nhau.

**Đầu ra (làm được sau module):**
- [O4] Phân cụm khách hàng bằng KMeans trên dữ liệu đã chuẩn hóa.
- [O5] Mô tả từng cụm bằng ngôn ngữ kinh doanh.

**Kiến thức cốt lõi**
- **[Khóa học]** K-means cực tiểu inertia và cần biết trước số cụm.

**Hiểu lầm và lỗi hay gặp:**
- "Không cần chuẩn hóa dữ liệu trước khi chạy KMeans." -> KMeans dùng khoảng cách, nên biến có thang đo lớn (ví dụ thu nhập) sẽ lấn át biến nhỏ (tuổi); hãy chuẩn hóa trước.

**Tài liệu**
- [scikit-learn Clustering - K-means](https://scikit-learn.org/stable/modules/clustering.html#k-means) (30 phút) - Mục 2.3.2

**Thực hành**
- Khởi động (15 phút): Dự đoán KMeans chia 6 điểm trên giấy thành 2 cụm thế nào, rồi chạy để kiểm.. DoD: Dự đoán và kết quả được so..
- Cốt lõi (100 phút): Phân cụm khách hàng theo tần suất mua, số tiền và thời gian từ lần mua cuối; chọn số cụm bằng đồ thị inertia.. DoD: Đồ thị inertia, số cụm được chọn có lý do, bảng mô tả từng cụm..
- Thử thách (45 phút): Chạy KMeans trước và sau khi chuẩn hóa, so sánh các cụm.. DoD: Hai kết quả và giải thích khác biệt..

**Tự kiểm tra**
1. (Nhớ) KMeans cần tham số nào bắt buộc phải chọn?
2. (Giải thích) Inertia giảm khi tăng số cụm. Vậy có nên chọn số cụm thật lớn?
3. (Dự đoán) Chạy KMeans hai lần với random_state khác nhau, nhãn cụm có giống nhau không?
4. (Áp dụng) Đặt tên một cụm có tần suất mua cao và số tiền lớn.

<details><summary>Đáp án</summary>

1. Số cụm n_clusters.
2. Không; inertia giảm dần tới 0 khi mỗi điểm là một cụm, hãy tìm điểm gãy (elbow) và cụm có ý nghĩa kinh doanh.
3. Có thể khác: số thứ tự cụm đổi chỗ, đôi khi cả cách chia cũng khác.
4. Ví dụ "khách hàng trung thành giá trị cao", kèm hành động giữ chân phù hợp.

</details>

**Checkpoint:** [ ] Bảng mô tả cụm có lý do chọn số cụm; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

## 5. Ôn tập giãn cách và ôn xen kẽ

Mỗi lượt 5-10 phút: trả lời lại 2-3 câu tự kiểm tra (ưu tiên câu từng sai), đọc lại Sổ lỗi của module; đúng cả lượt D+7 và D+21 thì coi là vững. Ngày ôn không phải ngày học thì làm đầu buổi gần nhất; học trễ thì tính lại từ ngày xong thật.

| Module | Học xong | D+1 | D+3 | D+7 | D+21 |
|---|---|---|---|---|---|
| M1 | Theo lịch | D+1 | D+3 | D+7 | D+21 |
| M2 | Theo lịch | D+1 | D+3 | D+7 | D+21 |
| M3 | Theo lịch | D+1 | D+3 | D+7 | D+21 |
| M4 | Theo lịch | D+1 | D+3 | D+7 | D+21 |
| M5 | Theo lịch | D+1 | D+3 | D+7 | D+21 |
| M6 | Theo lịch | D+1 | D+3 | D+7 | D+21 |
| M7 | Theo lịch | D+1 | D+3 | D+7 | D+21 |
| M8 | Theo lịch | D+1 | D+3 | D+7 | D+21 |
| M9 | Theo lịch | D+1 | D+3 | D+7 | D+21 |
| M10 | Theo lịch | D+1 | D+3 | D+7 | D+21 |
| M11 | Theo lịch | D+1 | D+3 | D+7 | D+21 |

## 6. Dự án tổng hợp

**Dự án cuối khóa: từ câu hỏi đến khuyến nghị:** Chọn một bộ dữ liệu mở có ý nghĩa với bạn, đặt một câu hỏi kinh doanh hoặc xã hội, đi đủ các pha CRISP-DM: làm sạch, EDA, một kiểm định, một mô hình trong Pipeline đánh giá bằng cross-validation, và trình bày kết luận cho người không chuyên.
- **DoD:** Notebook chạy lại được từ đầu; README nêu câu hỏi, dữ liệu, phương pháp, kết quả, giới hạn; 5 slide trình bày cho người không chuyên.
- **Phạm vi:** Mọi module M1-M11

## 7. Sổ lỗi và cách hỏi DeepTutor

**Mẫu Sổ lỗi** (`so_loi.md`, mỗi lỗi một mục):

```text
Ngày | Module | Loại gap: cấu trúc / ca biên / cú pháp / quy trình
Triệu chứng (lỗi chính xác, lệnh đã chạy):
Giả thuyết ban đầu:      Nguyên nhân gốc:      Cách sửa:
Quy tắc rút ra ("Khi ... thì ..."):      Ôn lại: D+1, D+7
```

**Hỏi DeepTutor.** Thang gợi ý 5 mức: (1) chỉ ra triệu chứng; (2) câu hỏi dẫn dắt (ranh giới, bất biến, luồng dữ liệu); (3) phản ví dụ tối thiểu; (4) mã giả hoặc chữ ký API; (5) code đầy đủ chỉ khi bạn nói rõ "Show me the full code". Hỏi "giải giúp bài này" mà không kèm suy luận thì chỉ nhận mức 1-2. Mẫu: **Mục tiêu** (bài, DoD) / **Đã thử** (2-3 việc, kết quả) / **Lỗi chính xác** (nguyên văn, kèm lệnh) / **Giả thuyết** / **Mức gợi ý muốn nhận**. Không dán API key hay nội dung `.env`.

## 8. Tài liệu cũ trong thư mục này

Tất cả tài liệu tạo mới đều tuân thủ nguyên tắc evidence-based và định dạng của lộ trình.

## 9. Theo dõi tiến độ

- [ ] M1 Nhập môn và Python căn bản
- [ ] M2 NumPy
- [ ] M3 pandas
- [ ] M4 Trực quan hóa
- [ ] M5 Thống kê
- [ ] M6 SQL
- [ ] M7 EDA và làm sạch
- [ ] M8 ML 1: hồi quy
- [ ] M9 ML 2: phân loại và đánh giá
- [ ] M10 Pipeline và rò rỉ dữ liệu
- [ ] M11 Phân cụm
- [ ] Dự án cuối khóa

## 10. Nguồn tham khảo

| Tên | URL / Đường dẫn | Nhãn | Chất lượng |
|---|---|---|---|
| [The Python Tutorial - An Informal Introduction to Python](https://docs.python.org/3/tutorial/introduction.html) | https://docs.python.org/3/tutorial/introduction.html | **[Khóa học]** | 5/5 (Tài liệu chính thức của Python: số, chuỗi, list cho người mới.) |
| [The Python Tutorial - More Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html) | https://docs.python.org/3/tutorial/controlflow.html | **[Khóa học]** | 5/5 (Tài liệu chính thức: if, for, range, hàm.) |
| [The Python Tutorial - Data Structures](https://docs.python.org/3/tutorial/datastructures.html) | https://docs.python.org/3/tutorial/datastructures.html | **[Khóa học]** | 5/5 (Tài liệu chính thức: list, dict, tuple, set.) |
| [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) | https://numpy.org/doc/stable/user/absolute_beginners.html | **[Khóa học]** | 5/5 (Hướng dẫn chính thức của NumPy cho người mới.) |
| [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) | https://pandas.pydata.org/docs/user_guide/10min.html | **[Khóa học]** | 5/5 (Hướng dẫn nhập môn chính thức của pandas.) |
| [pandas User Guide - Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) | https://pandas.pydata.org/docs/user_guide/missing_data.html | **[Khóa học]** | 5/5 (Tài liệu chính thức về dữ liệu thiếu.) |
| [Matplotlib - Quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html) | https://matplotlib.org/stable/users/explain/quick_start.html | **[Khóa học]** | 5/5 (Hướng dẫn chính thức của Matplotlib.) |
| [SQLite - SELECT](https://www.sqlite.org/lang_select.html) | https://www.sqlite.org/lang_select.html | **[Khóa học]** | 5/5 (Tài liệu chính thức cú pháp SELECT của SQLite, chạy được ngay trong Python.) |
| [scikit-learn - Getting Started](https://scikit-learn.org/stable/getting_started.html) | https://scikit-learn.org/stable/getting_started.html | **[Khóa học]** | 5/5 (Tài liệu chính thức: fit, predict, pipeline, đánh giá.) |
| [scikit-learn - Cross-validation: evaluating estimator performance](https://scikit-learn.org/stable/modules/cross_validation.html) | https://scikit-learn.org/stable/modules/cross_validation.html | **[Khóa học]** | 5/5 (Tài liệu chính thức về train/test và cross-validation.) |
| [scikit-learn - Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html) | https://scikit-learn.org/stable/common_pitfalls.html | **[Khóa học]** | 5/5 (Tài liệu chính thức về rò rỉ dữ liệu và tiền xử lý không nhất quán.) |
| [scikit-learn - Metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html) | https://scikit-learn.org/stable/modules/model_evaluation.html | **[Khóa học]** | 5/5 (Tài liệu chính thức về các chỉ số đánh giá mô hình.) |
| [scikit-learn - Clustering](https://scikit-learn.org/stable/modules/clustering.html) | https://scikit-learn.org/stable/modules/clustering.html | **[Khóa học]** | 5/5 (Tài liệu chính thức về k-means và phân cụm.) |
| [Wikipedia: Data science](https://en.wikipedia.org/wiki/Data_science) | https://en.wikipedia.org/wiki/Data_science | **[Mở rộng]** | 4/5 (Định nghĩa tổng quan và lịch sử, có trích dẫn.) |
| [Wikipedia: Cross-industry standard process for data mining (CRISP-DM)](https://en.wikipedia.org/wiki/Cross-industry_standard_process_for_data_mining) | https://en.wikipedia.org/wiki/Cross-industry_standard_process_for_data_mining | **[Mở rộng]** | 4/5 (Mô tả quy trình 6 pha phổ biến của dự án dữ liệu.) |
| [Wikipedia: Project Jupyter](https://en.wikipedia.org/wiki/Project_Jupyter) | https://en.wikipedia.org/wiki/Project_Jupyter | **[Mở rộng]** | 4/5 (Giới thiệu notebook, kernel và cell.) |
| [Wikipedia: Standard deviation](https://en.wikipedia.org/wiki/Standard_deviation) | https://en.wikipedia.org/wiki/Standard_deviation | **[Mở rộng]** | 4/5 (Định nghĩa chuẩn về độ lệch chuẩn.) |
| [Wikipedia: Confidence interval](https://en.wikipedia.org/wiki/Confidence_interval) | https://en.wikipedia.org/wiki/Confidence_interval | **[Mở rộng]** | 4/5 (Định nghĩa và cách hiểu sai phổ biến về khoảng tin cậy.) |
| [Wikipedia: p-value](https://en.wikipedia.org/wiki/P-value) | https://en.wikipedia.org/wiki/P-value | **[Mở rộng]** | 4/5 (Định nghĩa p-value và các hiểu lầm.) |
| [Wikipedia: Overfitting](https://en.wikipedia.org/wiki/Overfitting) | https://en.wikipedia.org/wiki/Overfitting | **[Mở rộng]** | 4/5 (Định nghĩa overfitting và underfitting.) |
