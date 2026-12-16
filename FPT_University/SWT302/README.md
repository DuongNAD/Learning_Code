# SWT302 - Kiểm thử phần mềm (Block 5, Fall 2026)

Dự án Maven (Java 17, JUnit 5.11). Code bài tập nằm trong `src/main/java/com/bionexus/`, test trong `src/test/java/com/bionexus/`.

Chạy toàn bộ test: `mvn test` (hoặc nút Run trong IntelliJ).

Việc cần làm và hạn chót: [TASKS.md](TASKS.md).

## Tình trạng (cập nhật 2026-12-13)

| Hạng mục | Nội dung | Trạng thái |
|---|---|---|
| Lab1 | Static testing: review code bằng SonarQube | Chưa ghi nhận |
| Lab2 | Unit test với JUnit (đề chẵn/lẻ bên dưới) | Xong (người học xác nhận 2026-12-13) |
| Lab3 | System test: viết test case theo mẫu Excel | Chưa làm, chờ đề chính thức |
| Lab4 | Nghiên cứu tool: Nhóm 4 - REST Assured, thuyết trình thứ 6 | Làm sau Lab3 |
| PT2 | Bài kiểm tra trên lớp | Thứ Hai 2026-12-14 (giờ thi chưa xác nhận) |

Nguồn: tin nhắn của giảng viên trong nhóm lớp, 01/12 đến 10/12/2026.

## Quy tắc giảng viên đặt cho bài JUnit

- Chương trình Java console có hàm `main`, cho người dùng nhập tham số từ bàn phím.
- Test case JUnit phải bao phủ các tình huống mà đề đưa ra.
- Hiểu rõ các trường trong một JUnit test case. Hàm quan trọng nhất là `assertEquals(expected, actual)`: phải giải thích được expected và actual là gì, lấy hoặc tính ở đâu.
- Expected phải tính tay theo đề và ghi rõ cách tính ngay trong code test. Không chép kết quả chạy hàm `main` sang: chép như vậy thì test lúc nào cũng pass, test case không còn ý nghĩa.
- Mẫu giảng viên đưa (đề tiền điện, 1350 kWh):
  `double expected = (50 * 1700 + 50 * 2000 + 100 * 2500 + 100 * 2800 + 100 * 3000 + 950 * 3200) * 1.1 + 5000;`

Bài mẫu trong repo: [TinhThueThuNhap.java](src/main/java/com/bionexus/TinhThueThuNhap.java) và [TinhThueThuNhapTest.java](src/test/java/com/bionexus/TinhThueThuNhapTest.java): 9 decision, 10 test là số tối thiểu để phủ 100% statement và 100% decision, mỗi expected có dòng tính tay.

## Lab2 - đề bài (lưu lại để ôn PT2)

### Đề lẻ: Electricity Bill Calculation

| Bậc | kWh | Giá (VND/kWh) |
|---|---|---|
| 1 | 0 - 50 | 1,700 |
| 2 | 51 - 100 | 2,000 |
| 3 | 101 - 200 | 2,500 |
| 4 | 201 - 300 | 2,800 |
| 5 | 301 - 400 | 3,000 |
| 6 | trên 400 | 3,200 |

Cộng thêm: VAT 10% trên tiền điện; phí bảo trì lưới 5,000 VND.

### Đề chẵn: Rice Purchase Calculation

| Bậc | Số kg | Giá (VND/kg) |
|---|---|---|
| 1 | 0 - 10 | 15,000 |
| 2 | 11 - 20 | 14,500 |
| 3 | 21 - 50 | 14,000 |
| 4 | 51 - 100 | 13,500 |
| 5 | trên 100 | 13,000 |

Cộng thêm: VAT 5% trên tiền gạo; phí giao hàng 10,000 VND nếu mua dưới 30 kg, từ 30 kg miễn phí; khách thân thiết giảm 2% tiền gạo trước thuế.

### Bẫy hay gặp

- Lũy tiến hay đồng giá: mẫu tiền điện của giảng viên tính lũy tiến (mỗi bậc nhân giá của bậc đó). Đề gạo không nói rõ: phải chọn một cách hiểu và ghi giả định vào comment test.
- Thứ tự phép tính: đề gạo giảm 2% trước rồi mới tính VAT. VAT chỉ tính trên tiền điện hoặc tiền gạo; phí lưới và phí giao hàng cộng sau, không chịu VAT (đúng như mẫu tiền điện của giảng viên).
- Biên: 50/51, 100/101, 400/401 kWh; 10/11, 20/21, 29/30, 50/51, 100/101 kg; giá trị 0 và giá trị âm.
- Số lẻ: 10.5 kg rơi vào khe giữa bậc 1 và bậc 2 nếu viết `<= 10` rồi `>= 11`.
- `assertEquals(double, double)` không có delta so sánh chính xác từng bit. Nếu code tính `cost + cost * 0.1` còn test tính `cost * 1.1`, kết quả có thể lệch ở chữ số cuối và test fail: dùng `assertEquals(expected, actual, 0.01)`.

## Lab3 - System test

Mẫu cột test case (ví dụ BMI giảng viên gửi 10/12):

| ID | Test Case Description | Pre-Condition | Test Case Procedure | Expected Output | Result | Test date (dd/mm/yyyy) |
|---|---|---|---|---|---|---|

- Expected Output là giá trị tester tự tính ra theo SRS, tức là giá trị mong muốn chương trình phải chạy ra.
- Result ban đầu ghi `Untest`.
- Ví dụ trong mẫu: nhập hợp lệ thì hiện BMI và phân loại; Age nhỏ hơn 2 hoặc lớn hơn 120 thì báo lỗi "Input data for Age is out of range".
- Đề Lab3 chính thức chưa có trong nhóm lớp.

## Lab4 - Nghiên cứu tool

Yêu cầu:
1. Cả nhóm làm slide giới thiệu tool: điểm mạnh, điểm yếu, các tính năng cơ bản.
2. Demo tool với các tính năng đó trên dự án của nhóm.

Nhóm 4-5 người. Lab4 làm cuối cùng, sau Lab3.

| Nhóm | Tool | Mục đích | Thứ tự thuyết trình |
|---|---|---|---|
| 1 | Postman | Test API (GET, POST, PUT, DELETE) | 3 |
| 2 | Selenium | Test giao diện web tự động (end-to-end) | 4 |
| 3 | Mockito | Mock dữ liệu backend khi test | 5 |
| 4 | REST Assured | Test API bằng code Java | 6 |
| 5 | Cypress | Test frontend React, debug UI | 1 |
| 6 | JMeter | Test hiệu năng, tải hệ thống | 2 |

Nhóm mình: Nhóm 4, REST Assured, thuyết trình cuối cùng (thứ 6).

Lưu ý cho REST Assured: tool này gọi một REST API đang chạy rồi kiểm tra status code, header và JSON trả về, nên nhóm cần chốt sớm dự án có API thật (ví dụ backend Spring Boot hoặc servlet trả JSON). Đề ghi demo "trên dự án của mình", nên dùng API công khai thay thế có thể không được chấp nhận (chưa hỏi giảng viên).

## PT2 - Thứ Hai 2026-12-14

Phạm vi PT2 giảng viên chưa nói trong nhóm lớp (chưa xác minh). Nội dung đã dạy đến 10/12 là unit test (JUnit, assertEquals, phủ statement/decision) và mẫu test case hệ thống, nên ôn theo hai mảng đó.

Tự kiểm tra trước khi đi thi:
1. Từ một hàm có nhiều nhánh, vẽ flowchart, đếm decision và nói được số test tối thiểu để phủ 100% statement và 100% decision.
2. Tính tay expected cho từng test, ghi cách tính vào comment.
3. Viết được một test JUnit hoàn chỉnh không nhìn mẫu: `@Test`, `@DisplayName`, `assertEquals(expected, actual)` và bản có delta.
4. Chọn giá trị biên cho một trường nhập (như Age của BMI) và viết thành dòng test case theo mẫu Lab3.
5. Đọc một đoạn test và chỉ ra lỗi (tên method trùng, chuỗi thiếu dấu nháy, expected sai, comment không khớp code).
