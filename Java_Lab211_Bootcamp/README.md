# FPT University Java LAB211 Bootcamp: Zero to Hero (9+ Defense)

> **Dành tặng:** Sinh viên FPT University học LAB211 (OOP with Java Lab).  
> **Mục tiêu:** Nắm chắc kiến trúc OOP, làm chủ Console Input không bao giờ crash, giải quyết trơn tru các đề Lab kinh điển, và tự tin vượt qua vòng phỏng vấn bảo vệ 1-on-1 (Viva defense) với điểm 9+.

---

## 1. Lộ trình 7 Sprint (The 7-Sprint Master Roadmap)

Lộ trình được thiết kế theo tư duy kỹ sư thực chiến, đi từ bản chất bộ nhớ máy tính đến kiến trúc phần mềm chuẩn mực:

```
[Sprint 0] Java Zero to One: Nhập môn lập trình Java từ con số 0
   ↓
[Sprint 1] Scanner Trap & Crash-Proof Input
   ↓
[Sprint 2] SRP & Menu Architecture (No Logic in Main)
   ↓
[Sprint 3] Collections, Generics & Deep Sorting (Comparable vs Comparator)
   ↓
[Sprint 4] OOP Polymorphism & Custom Business Exceptions
   ↓
[Sprint 5] Regex Validation, Strict Date & CSV File I/O
   ↓
[Sprint 6] 3-Tier / MVC Architecture & Viva Defense Preparation
```

| Sprint | Chủ đề chính | File tài liệu | Kỹ năng đạt được sau Sprint |
| :---: | :--- | :--- | :--- |
| **Sprint 0** | Java Zero to One (Nhập môn từ con số 0) | [sprint_00_java_foundations.md](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint_00_java_foundations.md) | Nắm chắc JDK, JVM, biến, toán tử, if-else, vòng lặp, hàm, mảng 1D, String cơ bản và thực hành [sprint_00_foundations_practice.md](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/exercises/sprint_00_foundations_practice.md). |
| **Sprint 1** | Scanner Buffer Trap & Primitive Validation | [sprint1_scanner_buffer_primitive_validation.md](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint1_scanner_buffer_primitive_validation.md) | Xóa bỏ vĩnh viễn lỗi trôi lệnh `nextLine()`, input không bao giờ crash khi giảng viên gõ linh tinh. |
| **Sprint 2** | SRP & Menu Architecture | [sprint2_srp_model_view_menu.md](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint2_srp_model_view_menu.md) | Không viết code spaghetti trong `main()`, tách bạch Model, View và Controller. |
| **Sprint 3** | Collections, Generics & Deep Sorting | [sprint3_collections_generics_sorting.md](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint3_collections_generics_sorting.md) | Làm chủ `ArrayList`, phân biệt bản chất `Comparable` vs `Comparator`, sort đa tiêu chí trong 30 giây. |
| **Sprint 4** | OOP Polymorphism & Custom Exceptions | [sprint4_oop_polymorphism_custom_exception.md](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint4_oop_polymorphism_custom_exception.md) | Kế thừa, đa hình danh sách động, tự tạo `DuplicateIdException`, không dùng cờ return thô sơ. |
| **Sprint 5** | Regex, Strict Date & CSV File I/O | [sprint5_regex_date_file_io.md](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint5_regex_date_file_io.md) | Bắt lỗi Email/Phone/Mã SV bằng Regex, chặn ngày ảo (31/02), đọc ghi file CSV an toàn với `try-with-resources`. |
| **Sprint 6** | 3-Tier/MVC Architecture & Packaging | [sprint6_3tier_mvc_architecture.md](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint6_3tier_mvc_architecture.md) | Phân tầng chuẩn enterprise (`entity`, `controller`, `view`, `utils`), `Main.java` chỉ có 3 dòng code. |

### Bảng tra cứu & Theo dõi tiến độ học tập (Progress Tracker)

| Sprint | Mục tiêu cốt lõi | Tài liệu lý thuyết | Bài tập thực hành / Lab | Tiến độ |
| :---: | :--- | :--- | :--- | :---: |
| **Sprint 0** | Nhập môn từ số 0, JDK, NetBeans/IntelliJ, biến, mảng, chuỗi | [Slide Sprint 0](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint_00_java_foundations.md) | [5 Bài tập thực hành gõ tay](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/exercises/sprint_00_foundations_practice.md) | `[ ]` |
| **Sprint 1** | Xóa lỗi trôi lệnh Scanner buffer trap, validate số nguyên/thực | [Slide Sprint 1](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint1_scanner_buffer_primitive_validation.md) | [J1.S.P0001 (Bubble Sort)](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/exercises/J1.S.P0001_BubbleSort.md) | `[ ]` |
| **Sprint 2** | Nguyên lý SRP, cấu trúc Menu điều hướng, cấm logic trong main | [Slide Sprint 2](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint2_srp_model_view_menu.md) | [J1.S.P0052 (East Asia Countries)](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/exercises/J1.S.P0052_EastAsiaCountries.md) | `[ ]` |
| **Sprint 3** | Collections, Generics, Comparator vs Comparable, sort đa tiêu chí | [Slide Sprint 3](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint3_collections_generics_sorting.md) | [J1.S.P0071 (Task Management)](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/exercises/J1.S.P0071_TaskManagement.md) | `[ ]` |
| **Sprint 4** | Kế thừa, Đa hình danh sách động, Custom Business Exception | [Slide Sprint 4](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint4_oop_polymorphism_custom_exception.md) | [J1.L.P0022 (Candidate Management)](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/exercises/J1.L.P0022_CandidateManagement.md) | `[ ]` |
| **Sprint 5** | Regex chuẩn, Strict Date (chặn 31/02), Đọc/ghi CSV an toàn | [Slide Sprint 5](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint5_regex_date_file_io.md) | [J1.S.P0072 (User Management MD5)](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/exercises/J1.S.P0072_UserManagement_MD5.md) | `[ ]` |
| **Sprint 6** | Kiến trúc 3-Tier/MVC Enterprise, đóng gói ZIP, Viva defense 9+ | [Slide Sprint 6](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint6_3tier_mvc_architecture.md) | [J1.L.P0009 (Zip Compressor)](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/exercises/J1.L.P0009_ZipCompressor.md) | `[ ]` |

---

## 2. Tiêu chuẩn chấm điểm Code Review tại FPT (Checklist)

Giảng viên FPT Lab review code theo các tiêu chí khắt khe sau đây:

- [ ] **1. Crash-Proof Invariant (Chống sập console):** Mọi thao tác nhập số, ngày tháng, chuỗi ký tự phải được bọc trong vòng lặp vô hạn `while(true)` và `try-catch`. Giảng viên gõ chữ cái vào ô nhập tuổi, gõ số âm vào ô diện tích, gõ `31/02/2024` vào ô ngày sinh đều phải báo lỗi thân thiện và cho nhập lại.
- [ ] **2. Clean Architecture (Phân tách trách nhiệm):**
  - `Model/Entity`: Tuyệt đối **KHÔNG** chứa `Scanner` hoặc `System.out.println()`.
  - `Controller/Manager`: Tuyệt đối **KHÔNG** gọi `System.out.println()` hay `Scanner` trực tiếp. Mọi thông báo hiển thị thuộc về tầng `View`.
  - `Main.java`: Chỉ khởi tạo View và chạy menu. Cấm viết switch-case xử lý data trong `main()`.
- [ ] **3. Encapsulation (Tính đóng gói):** 100% thuộc tính của Model phải là `private`. Truy xuất qua `getters`/`setters`.
- [ ] **4. Naming Convention:**
  - Tên class: `PascalCase` (`EastAsiaCountry`, `CandidateManager`).
  - Tên method & biến: `camelCase` (`candidateList`, `findById`).
  - Hằng số: `UPPER_SNAKE_CASE` (`MAX_CAPACITY`).
  - Tên package: Chữ thường hoàn toàn (`model`, `controller`, `view`, `utils`).
- [ ] **5. No Magic Numbers:** Các số cố định (như giờ làm việc `8.0`, `17.5`, giới hạn 11 nước) phải được định nghĩa bằng `final static` hằng số rõ nghĩa.
- [ ] **6. Leak-Proof I/O:** Mọi luồng đọc ghi file (`BufferedReader`, `BufferedWriter`, `ZipOutputStream`) phải sử dụng cú pháp `try-with-resources`.

---

## 3. Cấu trúc thư mục kho tài liệu

```
Java_Lab211_Bootcamp/
├── README.md                      # Tài liệu tổng quan, lộ trình, checklist
├── viva_defense.md                # Bí kíp bảo vệ 1-on-1, live-refactor 60s & 15 câu hỏi xoáy
├── slides/                        # Tóm tắt lý thuyết cốt lõi từng Sprint
│   ├── sprint_00_java_foundations.md
│   ├── sprint1_scanner_buffer_primitive_validation.md
│   ├── sprint2_srp_model_view_menu.md
│   ├── sprint3_collections_generics_sorting.md
│   ├── sprint4_oop_polymorphism_custom_exception.md
│   ├── sprint5_regex_date_file_io.md
│   └── sprint6_3tier_mvc_architecture.md
├── src/
│   └── utils/
│       ├── Validator.java         # Bộ thư viện chuẩn kiểm tra input chống crash
│       └── ValidatorTest.java     # Test suite tự động cho Validator
└── exercises/                     # Hướng dẫn chi tiết từng bài Lab tiêu biểu
    ├── sprint_00_foundations_practice.md
    ├── J1.S.P0001_BubbleSort.md
    ├── J1.S.P0052_EastAsiaCountries.md
    ├── J1.S.P0071_TaskManagement.md
    ├── J1.L.P0022_CandidateManagement.md
    ├── J1.S.P0072_UserManagement_MD5.md
    └── J1.L.P0009_ZipCompressor.md
```

---

## 4. Hướng dẫn sử dụng kho tài liệu này

### Bước 0: Nhập môn từ số 0 (Dành cho người mới bắt đầu)
- Nếu bạn chưa từng viết code hoặc quên kiến thức nền tảng, hãy bắt đầu ngay với:
  - Slide lý thuyết: [`sprint_00_java_foundations.md`](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/slides/sprint_00_java_foundations.md) để hiểu cơ chế JDK/JVM, biến, if-else, vòng lặp, hàm, mảng và chuỗi.
  - Bộ 5 bài tập thực hành gõ tay: [`sprint_00_foundations_practice.md`](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/exercises/sprint_00_foundations_practice.md) để luyện tư duy giải quyết vấn đề từ dễ đến vừa.

### Bước 1: Sao chép bộ công cụ `Validator.java`
- File [`Validator.java`](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/src/utils/Validator.java) là "vũ khí bí mật" giúp code của bạn không bao giờ bị crash console.
- Copy package `utils` vào project NetBeans / IntelliJ của bạn và sử dụng các hàm:
  - `Validator.getInt("Nhập lựa chọn: ", "Lỗi!", 1, 5)` (hoặc không giới hạn biên: `Validator.getInt(...)`)
  - `Validator.getDouble("Nhập diện tích: ", "Lỗi!", 0.1, Double.MAX_VALUE)` (chống sập khi gõ `NaN` hay `Infinity`)
  - `Validator.getDate("Nhập ngày sinh (dd/MM/yyyy): ", "Lỗi ngày!", "dd/MM/yyyy")` (chặn 100% ngày ảo `31/02` và ký tự thừa `29/02/2024extra`)
  - `Validator.getEmail("Nhập email: ")` (chuẩn format regex email)
  - `Validator.getPhone("Nhập số điện thoại: ")` (tối thiểu 10 số, hoặc `getPhone(prompt, 10, 11)`)
  - `Validator.getYesNo("Bạn có muốn tiếp tục không?")` (chấp nhận Y/N, Yes/No không phân biệt hoa thường)
  - `Validator.normalizeName("  nguYen   vAn  a ")` -> trả về chuẩn `"Nguyen Van A"` (hỗ trợ tiếng Việt có dấu và khoảng trắng không ngắt `\u00A0`)

### Bước 2: Học lý thuyết từng Sprint
- Đọc lần lượt các file slide trong thư mục `slides/`.
- Chú ý phần **1-Minute Socratic Check** ở cuối mỗi slide — đây chính là những câu hỏi giảng viên hay hỏi nhất!

### Bước 3: Thực hành các bài Lab trong `exercises/`
- Mỗi bài Lab đi kèm:
  - Sơ đồ lớp (Class diagram)
  - Quy tắc bất biến (Invariants)
  - Code mẫu kiến trúc chuẩn
  - Bẫy phỏng vấn của giảng viên và cách giải trong 60 giây.

### Bước 4: Luyện tập bảo vệ trước ngày thi với `viva_defense.md`
- Mở file [`viva_defense.md`](file:///d:/02_Learning_Knowledge/Java_Lab211_Bootcamp/viva_defense.md).
- Tự bấm giờ 60 giây và gõ code thay đổi yêu cầu (Đổi chiều sắp xếp, thêm thuộc tính, thêm class con, đổi thuật toán băm).
- Ôn luyện 15 câu hỏi lý thuyết hóc búa nhất về bộ nhớ, con trỏ, đa hình và ngoại lệ.

---

## 5. Hướng dẫn biên dịch và kiểm tra bằng dòng lệnh

Bạn có thể mở terminal (PowerShell hoặc CMD) tại thư mục này để biên dịch và chạy test:

```powershell
# Biên dịch Validator và Test Suite
javac -d bin src/utils/Validator.java src/utils/ValidatorTest.java

# Chạy test tự động với cờ kiểm tra assertion (-ea)
java -ea -cp bin utils.ValidatorTest
```

Nếu màn hình hiển thị:
```
=== ALL VALIDATOR TESTS PASSED ===
```
Nghĩa là toàn bộ hệ thống kiểm định input đã hoạt động hoàn hảo và sẵn sàng cho mọi bài thi!
