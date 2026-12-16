# Học bất kỳ thứ gì từ số 0

Bạn không cần dự án mới. Hệ thống trong ổ này đã làm được việc đó cho mọi chủ đề, lập trình hay không. Trang này chỉ cách gọi nó.

## Cách bắt đầu

Mở một agent (Claude Code, Codex, Antigravity) trong thư mục `02_Learning_Knowledge` và nói:

> Tôi muốn học **[chủ đề]** từ số 0. Mục tiêu: **[để làm gì]**. Mỗi tuần tôi có **[số giờ]**.

Có thể dán kèm một bài viết hay lộ trình bạn thấy trên mạng; agent sẽ dùng nó làm khung, rồi kiểm chứng bằng nguồn gốc.

## Agent sẽ làm gì

| Bước | Công cụ | Bạn nhận được |
| :--- | :--- | :--- |
| 1. Kiểm tra hạn chót và số môn đang học (tối đa 5) | Sirius | Cảnh báo việc sắp trễ; đề xuất tạm dừng môn khác nếu quá tải |
| 2. Hỏi nhanh tối đa 4 câu | | Mục tiêu, trình độ, số giờ, công cụ |
| 3. Tìm và lưu tài liệu, rút dữ kiện có trích dẫn | Polaris | Danh sách nguồn để bạn duyệt |
| 4. Dựng lộ trình theo module | Polaris | `ROADMAP.md`: mỗi module có đầu ra, kiến thức cốt lõi, hiểu lầm hay gặp, 3 tầng bài tập, câu tự kiểm tra |
| 5. Xếp lịch theo giờ rảnh thật | Polaris | Lịch theo tuần và việc trong `TASKS.md` |
| 6. Khi học từng bài | Aurora, Orion, Mira | Slide học có quiz, bài lab chấm bằng test thật, trình chạy từng dòng code |
| 7. Ôn để nhớ lâu | Vega | Thẻ ôn giãn cách mỗi ngày |
| 8. Giữ nhịp | Sirius | Kế hoạch hôm nay, bấm giờ học, tổng kết Chủ Nhật |

## Ví dụ đã làm

`Machine_Learning/10_Inference_Systems/ROADMAP.md`: lộ trình AI Inference Systems 9 module, 18 nguồn, 30 dữ kiện có trích dẫn, bắt đầu 2026-12-21.

## Ba thói quen để hệ thống không bị trôi

1. Chủ Nhật dành 10 phút: tick việc đã xong trong `ACTIVE_LEARNING.md`, sửa `Next Action`.
2. Không mở môn mới khi bảng đã đủ môn hoặc vượt số giờ thật của bạn (`Roadmaps/MASTER_ROADMAP.md` mục 0).
3. Lỡ buổi thì dời lịch, không học dồn để bù.
