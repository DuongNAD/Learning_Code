# Token, Access Token, JWT và API (học bằng Java)

Chủ đề tự học thuộc mảng [API](file:///D:/02_Learning_Knowledge/API). Code viết bằng Java với thư viện jjwt 0.11.5, bản đã có sẵn trong `.m2` của máy bạn.

## Mục tiêu

- Giải thích vì sao HTTP cần token, access token là gì, bearer token nghĩa là gì.
- Phân biệt access token và refresh token; 401 và 403.
- Mổ xẻ một JWT: header, payload, signature; base64url; HS256; claim `exp`, `iat`.
- Hiểu vì sao đọc payload bằng Base64 khác hẳn `parseClaimsJws`, và `parseClaimsJws` kiểm tra theo thứ tự nào.

## Slide

Mở trang khóa học: [slides/index.html](slides/index.html)

| Bài | Nội dung | Trạng thái |
| :-- | :-- | :-- |
| 1 | Token và Access Token (có phần cookie và session) | Đã có (33 slide) |
| 2 | JWT: ba phần và một chữ ký | Đã có (22 slide) |
| 3 | API và REST | Sắp có |
| 4 | Bảo vệ API bằng JWT trong Spring Boot | Sắp có |

Phím tắt: mũi tên phải hoặc Space để đi tiếp, `N` để mở ghi chú chi tiết của slide.

## Công cụ

- JDK 25 (đã cài; Java 17 trở lên đều chạy được).
- jjwt 0.11.5 và Jackson 2.14.2 trong `%USERPROFILE%\.m2\repository` (đã có, không cần tải).
- Không cần Maven: `java/run.ps1` tự ghép classpath và chạy file `.java` trực tiếp.

## Chạy các demo

Chạy trong PowerShell, từ thư mục `API/Token_JWT/java`:

```powershell
.\run.ps1 CookieDemo.java
java CookieDemo.java nojar
.\run.ps1 CreateToken.java
.\run.ps1 BearerGate.java
.\run.ps1 BearerGateTrace.java
.\run.ps1 Decode.java
.\run.ps1 Tamper.java
.\run.ps1 Expire.java
```

Ghi dự đoán của bạn vào slide trước, rồi mới chạy. `iat`, `exp` và chữ ký sẽ khác slide vì phụ thuộc giờ chạy.

| File | Dùng ở slide |
| :-- | :-- |
| `CookieDemo.java` | Bài 1: server phát cookie, dự đoán ba request, quiz `nojar` (chỉ cần JDK) |
| `BearerGate.java` | Bài 1: người gác cổng, dự đoán bốn request |
| `BearerGateTrace.java` | Bài 1: cùng hàm `check()` nhưng in ra từng dòng mỗi request chạy qua (slide "Bốn request đi qua check()") |
| `CreateToken.java` | Bài 2: token đầu tiên, bài tập 1 |
| `Decode.java`, `Tamper.java`, `Expire.java` | Bài 2: dự đoán 1, 2, 3 |

## Bài tập chính

Tự viết `java/VerifyManual.java` (bài tập 2 của bài 2): chỉ dùng `javax.crypto.Mac` để tính lại chữ ký HS256 và in `true`/`false`. File này chỉ cần JDK: `java VerifyManual.java <token>`.

## Lỗi thường gặp

- Nghĩ rằng payload JWT được mã hóa. Nó chỉ là base64url: ai có token cũng đọc được.
- Tin payload đọc bằng Base64 để phân quyền. Chỉ tin `Claims` trả về từ `parseClaimsJws` có khóa.
- Tính chữ ký trên JSON gốc. Chữ ký tính trên chuỗi base64url `header.payload`.
- Nhầm đơn vị: `Date` trong Java tính mili giây, `exp`/`iat` trong token tính giây.
- Secret quá ngắn: jjwt ném `WeakKeyException` nếu khóa HS256 dưới 32 byte (256 bit).
- Viết cứng secret trong code hoặc để giá trị dự phòng. Đọc từ biến môi trường, thiếu thì báo lỗi ngay.
- Trả 403 khi thiếu token. Thiếu hoặc sai token là 401; 403 là đã biết bạn là ai nhưng thiếu quyền.
- Dùng tên hàm của jjwt 0.12 với bản 0.11.5 (hoặc ngược lại): 0.12 đổi `setSubject` thành `subject`, `parserBuilder` thành `parser`, `parseClaimsJws` thành `parseSignedClaims`.

## Definition of Done

- [ ] Học xong bài 1 và bài 2, vòng điểm ở slide tổng kết mỗi bài từ 80% trở lên.
- [ ] Chạy 5 demo trong `java/`, đối chiếu với dự đoán đã ghi.
- [ ] `java VerifyManual.java <token>` in `true` với token hợp lệ và `false` khi sửa 1 ký tự trong payload.

## Nguồn

- Demo trong `java/` (chạy thật ngày 2026-12-09 với Java 25, jjwt 0.11.5).
- Chuẩn (nguồn ngoài): RFC 6749 (OAuth 2.0), RFC 6750 (Bearer Token), RFC 7515 (JWS), RFC 7518 (HS256), RFC 7519 (JWT), RFC 9110 (HTTP).
