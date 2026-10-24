# Bài Tập Lớn Cuối Khóa (Final Assignment): Đề Xuất Kinh Doanh Dựa Trên Dữ Liệu Viễn Thông (Company A PoC)

Chương trình: Global Consumer Intelligence (GCI World 2026 September) · Matsuo-Iwasawa Lab · Đại học Tokyo  
Tên bài tập: **Final Assignment — Telecom Company A Business Proposal (PoC)**  
Hạn chót nộp bài (Deadline): **Thứ Bảy, 28/11/2026 (11:30 UTC / 18:30 Giờ Việt Nam)**  
Cổng nộp bài: `https://edu.omnicamp.us/en/courses/170/reports/125/`  
Thư mục làm việc: [04_Assignments/Final_Assignment/](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Final_Assignment)

---

## 1. Bối Cảnh & Mục Tiêu (Scenario & Objective)

Bạn đóng vai một chuyên viên phân tích mới tại công ty tư vấn CNTT. Đội kinh doanh vừa giành được một dự án **PoC (Proof of Concept)** với **Company A** — một nhà cung cấp dịch vụ viễn thông. Company A sở hữu kho dữ liệu lịch sử khoảng 100.000 bản ghi × ~100 cột nhưng thiếu chuyên môn nội bộ để khai thác giá trị kinh doanh.

Nhiệm vụ của bạn:
1. Thực hiện **Phân tích khám phá dữ liệu (EDA)** trên hai bảng dữ liệu của Company A (`telecom/Client.csv` và `telecom/Record.csv`).
2. Kết hợp bằng chứng từ dữ liệu nội bộ và **phân tích thị trường (market analysis)** từ nguồn bên ngoài để xác định bài toán kinh doanh cốt lõi của khách hàng (ví dụ: giảm tỷ lệ rời mạng `churn`, tối ưu gói cước, chăm sóc nhóm khách hàng giá trị cao).
3. Xây dựng và đánh giá **ít nhất một mô hình học máy hoặc mô hình thống kê** phù hợp.
4. Thiết kế bản trình bày đề xuất kinh doanh (**tối đa 15 slides PDF**) kèm **ước lượng tác động định lượng** (doanh thu tăng thêm, chi phí tiết kiệm, mức giảm rủi ro rời mạng).

---

## 2. Cấu Trúc Học Liệu & Dữ Liệu Trong Thư Mục

- [README.docx](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Final_Assignment/README.docx): Đề bài, yêu cầu bắt buộc, quy tắc trích dẫn và tiêu chí chấm điểm chính thức.
- [ENG_Company_A_Dataset_Overview.docx](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Final_Assignment/ENG_Company_A_Dataset_Overview.docx): Mô tả ý nghĩa các trường dữ liệu của Company A (doanh thu tháng `rev_Mean`, số phút gọi `mou_Mean`, phí vượt mức `ovrrev_Mean`, số cuộc gọi rớt/chặn `drop_vce_Mean`, cuộc gọi CSKH `custcare_Mean`, trạng thái rời mạng `churn` trong 31–60 ngày tiếp theo, v.v.).
- [final_assignment_tutorial.pdf](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Final_Assignment/final_assignment_tutorial.pdf): Slide hướng dẫn cách triển khai Final Assignment.
- [tutorial.ipynb](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/04_Assignments/Final_Assignment/tutorial.ipynb): Notebook khởi động mẫu.
- `telecom/`:
  - `Client.csv` (~17.9 MB): Thông tin nhân khẩu học, hộ gia đình và thiết bị của khách hàng.
  - `Record.csv` (~30.1 MB): Lịch sử sử dụng cước, cuộc gọi, cước vượt định mức và nhãn `churn`.

---

## 3. Bảy Yêu Cầu Bắt Buộc Để Đạt Điểm Qua Môn (Mandatory Requirements)

1. **Đề xuất kinh doanh rõ ràng:** Vượt qua mức báo cáo kỹ thuật thuần túy; đưa ra đề xuất hành động kinh doanh cụ thể dựa trên insight từ dữ liệu.
2. **Dựa trên EDA thực tế của Company A:** Chỉ rõ các thách thức đặc thù của Company A từ dữ liệu.
3. **Xây dựng và báo cáo ít nhất 1 mô hình Học máy / Thống kê:**
   - **Bắt buộc ghi rõ trên slide:** Tên mô hình (Model Name), Thước đo đánh giá (Evaluation Metric) và Điểm số cụ thể (Score). Chỉ dán biểu đồ mà không ghi rõ 3 thông tin này sẽ không được tính.
   - Giải thích lý do chọn mô hình, cách xây dựng và cách kết quả định lượng từ mô hình dẫn tới đề xuất kinh doanh.
4. **Phân tích thị trường & Trích dẫn nguồn (Market Analysis & Citations):**
   - Sử dụng nguồn dữ liệu/báo cáo bên ngoài để phân tích thị trường.
   - Trích dẫn ngay trên slide (footnote/tag) **và** liệt kê đầy đủ trong mục References trên Omnicampus. Tỷ lệ trích dẫn trực tiếp không vượt quá 40%.
   - Nếu có sử dụng AI tạo sinh, phải dán URL lịch sử hội thoại vào danh mục tài liệu tham khảo.
5. **Trình bày dễ hiểu cho lãnh đạo doanh nghiệp (Executive-friendly):** Ngôn ngữ rõ ràng cho người không có nền tảng ML.
6. **Trực quan hóa đa dạng:** Sử dụng nhiều biểu đồ trực quan thay vì chỉ liệt kê bảng số thô.
7. **Tính nhất quán logic:** Mạch lập luận xuyên suốt từ Vấn đề -> Giả thuyết -> EDA -> Mô hình -> Đề xuất & Định lượng tác động.

---

## 4. Ba Sản Phẩm Nộp Lên Omnicampus & Quy Tắc Đặt Tên File

1. **Slides (`PDF`, tối đa 15 trang tính cả trang bìa, mục lục, chuyển mục, tài liệu tham khảo):**
   - Đặt tên theo Account Name Omnicampus: `Duongne2000.pdf` (kiểm tra quy tắc đặt tên chính xác trong mục 3 của `README.docx`).
2. **Danh sách Tài liệu tham khảo (List of References):**
   - Nhập trực tiếp vào ô `References` trên cổng nộp bài Omnicampus (khớp với các trích dẫn trên slide + kèm link lịch sử chat AI nếu sử dụng).
3. **Notebook phân tích (`Duongne2000.ipynb` hoặc `.py` / `.zip`):**
   - Chứa toàn bộ mã nguồn phân tích và huấn luyện mô hình có thể chạy tái lập lại kết quả.

---

## 5. Tiêu Chuẩn Hoàn Thành (Definition of Done - DoD)

- [ ] Hoàn thành bản khung 1 trang (Vấn đề kinh doanh, KGI/KPI, 3 giả thuyết, mô hình dự kiến) trước **08/11/2026**.
- [ ] Hoàn thành notebook EDA + mô hình dự đoán rời mạng / phân khúc khách hàng và bản nháp slide chạy được trước **21/11/2026** (sớm hơn hạn chót 1 tuần).
- [ ] Nộp đủ 3 hạng mục (PDF $\le 15$ slides, Notebook, References) lên Omnicampus trước **28/11/2026 18:30 VN**.
