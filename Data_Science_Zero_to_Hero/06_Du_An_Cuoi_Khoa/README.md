# Dự án cuối khóa

Bạn tự làm một dự án dữ liệu nhỏ: một câu hỏi, một bộ dữ liệu, một câu trả lời kèm giới hạn. Học Bài 12.1a và 12.1b trước khi bắt đầu.

## Con đường của dự án

![Sáu bước: hiểu bài toán cầm câu hỏi, hiểu dữ liệu cầm bảng thô, chuẩn bị cầm bảng sạch, phân tích cầm biểu đồ, đánh giá cầm phát hiện và giới hạn, trình bày cầm README và 5 slide](duong_6_buoc.png)

## Trong thư mục này

| File | Dùng để làm gì |
|---|---|
| `mau_README.md` | Mẫu trang giới thiệu dự án, điền vào các chỗ `____` |
| `mau_du_an.ipynb` | Notebook có sẵn tiêu đề 6 bước, câu hỏi gợi ý và hình ví dụ cho từng mục |
| `duong_6_buoc.png` | Hình 6 bước ở đầu trang này |

Trước khi sửa, hãy chép hai file này sang một thư mục riêng của bạn, ví dụ `du_an_cua_toi`. Đổi tên `mau_README.md` thành `README.md`.

Làm trên Colab thì [mở thẳng `mau_du_an.ipynb`](https://colab.research.google.com/github/DuongNAD/Learning_Code/blob/data-science-zero-to-hero/Data_Science_Zero_to_Hero/06_Du_An_Cuoi_Khoa/mau_du_an.ipynb?hl=vi) rồi bấm **Sao chép vào Drive** để có bản riêng.

## Việc cần làm

1. **Chọn câu hỏi.** Câu hỏi nói rõ đo gì, nhóm nào, thời gian nào. Ví dụ: "Danh mục nào có doanh thu thấp nhất năm 2025?". Câu "Làm sao để quán giàu hơn?" thì quá rộng.
2. **Tìm dữ liệu.** Gợi ý: Kaggle Datasets, UCI Machine Learning Repository, data.worldbank.org, hoặc sổ sách của chính bạn. Trước khi dùng, kiểm:
   - Giấy phép: có cho dùng không, có phải ghi nguồn không.
   - Ý nghĩa từng cột bạn dùng và đơn vị của nó.
   - Kích thước (`shape`, `head()`).
   - Không đưa tên, số điện thoại, địa chỉ của người khác vào dự án.

   Chưa tìm được dữ liệu thì dùng tạm `ban_hang.csv` của khóa học và ghi rõ đó là **dữ liệu mô phỏng**.
3. **Làm theo 6 bước.** Số giờ là gợi ý, không phải quy định.

| Bước | Sản phẩm nhỏ | Giờ dừng gợi ý |
|---|---|---|
| 1. Hiểu bài toán | Câu hỏi viết ra | 1 giờ |
| 2. Hiểu dữ liệu | Ghi chú về các cột và lỗi thấy được | 2 giờ |
| 3. Chuẩn bị dữ liệu | Hàm làm sạch chạy lại được | 3 giờ |
| 4. Phân tích, mô hình | 2-3 biểu đồ hoặc 1 mô hình | 3 giờ |
| 5. Đánh giá | Câu trả lời và giới hạn | 1 giờ |
| 6. Trình bày | README và 5 slide | 2 giờ |

Được quay lại bước trước. Đó là chuyện bình thường.

## Khi bí

Bí một việc quá 45 phút thì làm lần lượt:

1. Thu hẹp câu hỏi (một nhóm, một năm).
2. Bỏ phần mô hình; biểu đồ và trung vị trả lời rõ cũng là một dự án.
3. Đổi dữ liệu, chỉ khi thiếu cột cần thiết.

Ghi điều đã cắt vào mục Giới hạn.

## 5 slide cho người không chuyên

1. Câu hỏi.
2. Dữ liệu: từ đâu, bao nhiêu hàng, của thời gian nào.
3. Phát hiện thứ nhất, một biểu đồ, tiêu đề là câu trả lời.
4. Phát hiện thứ hai, một biểu đồ.
5. Giới hạn và đề xuất.

Dùng công cụ trình chiếu nào bạn quen cũng được.

## Danh sách tự chấm

- [ ] Câu hỏi nói rõ đo gì, nhóm nào, thời gian nào.
- [ ] Ghi nguồn và giấy phép của dữ liệu.
- [ ] Giải thích được ý nghĩa và đơn vị của từng cột đã dùng.
- [ ] Ghi lại mọi bước làm sạch và lý do.
- [ ] Khởi động lại notebook rồi chạy tất cả, không lỗi.
- [ ] Mỗi biểu đồ có tiêu đề, nhãn trục, đơn vị.
- [ ] Nếu có mô hình: tách train và test, so với baseline.
- [ ] Không kết luận nhân quả chỉ từ tương quan.
- [ ] Có mục Giới hạn viết thật.
- [ ] Người không chuyên đọc 5 slide và kể lại được ý chính.
