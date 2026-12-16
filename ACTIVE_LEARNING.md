---
document_type: active_learning_hub
version: 2.1.0
last_updated: 2026-11-15
master_index: file:///D:/02_Learning_Knowledge/INDEX.md
task_tracker: file:///D:/02_Learning_Knowledge/TASKS.md
wip_limit: 5
rfc2119_compliance: strict
emoji_policy: none
---

# Active Learning Hub & Focus Board

Master Knowledge Map: [INDEX.md](file:///D:/02_Learning_Knowledge/INDEX.md)
System Task Board: [TASKS.md](file:///D:/02_Learning_Knowledge/TASKS.md)

## WIP Directive & Operational Bounds
- 2-Tier Architecture: This board serves as the Macro-level router. Granular micro-tasks MUST be maintained inside each active project's dedicated `TASKS.md`. Cross-cutting infrastructure tasks MUST be maintained in central [TASKS.md](file:///D:/02_Learning_Knowledge/TASKS.md).
- WIP Limit: AI agents and learners MUST enforce a strict ceiling of 5 active subjects. AI agents MUST NEVER exceed 5 active subjects concurrently.
- Promotion Rule: A dormant topic from the backlog MUST NOT be promoted to active status; promotion is permitted ONLY IF an existing active subject is completed or explicitly parked.
- Parsing Invariance: Downstream tools (`pick_today.py`) parse the exact markdown sections `Today's Dynamic Goal` and `Active Projects`. Any edits MUST preserve heading names and bullet key formats (`- Directory:`, `- Tasks:`, `- Milestone:`, `- Checkpoint:`, `- Next Action:`). Heading structure MUST NEVER be altered arbitrarily.
- Time & Deadline Schema: All task items across boards MUST conform to `- [ ] [Deadline: YYYY-MM-DD HH:mm] [Priority: P0/P1/P2] Description`.

## Today's Dynamic Goal
- Date: 2026-12-09
- Subject: API (Token, Access Token, JWT)
- Target: Học bài 1-2 của khóa slide [Token, JWT và API](file:///D:/02_Learning_Knowledge/API/Token_JWT/slides/index.html), chạy các demo Java trong API/Token_JWT/java (jjwt 0.11.5, CookieDemo chỉ cần JDK) và tự viết VerifyManual.java kiểm chữ ký HS256 bằng javax.crypto.Mac.
- Definition of Done (DoD): Vòng điểm ở slide tổng kết bài 1 và bài 2 đạt từ 80%; các demo trong API/Token_JWT/java (gồm CookieDemo.java) đã chạy bằng run.ps1 và đối chiếu dự đoán; java API/Token_JWT/java/VerifyManual.java <token> in true với token hợp lệ và false khi sửa 1 ký tự payload.
- Status: In Progress
- Deadline: 2026-12-10 23:59
- Priority: P2

## Active Priority Watchlist & Deadlines
- [x] [Deadline: 2026-09-24 19:00] [Priority: P0] GCI World: Chuẩn bị nội dung Buổi 2 (2026-09-24): Xử lý dữ liệu hiệu năng cao với NumPy.
- [x] [Deadline: 2026-10-08 18:00] [Priority: P0] GCI World: Khảo sát điểm danh Buổi 1 (Attendance Survey Session 1) - Status OK.
- [x] [Deadline: 2026-10-08 18:00] [Priority: P0] GCI World: HW1 for Session 2 - Nộp bài tập tuần (Đã nộp 提出済 - Đạt 3/3 điểm tối đa).
- [x] [Deadline: 2026-10-15 18:00] [Priority: P0] GCI World: Nộp Attendance Survey Buổi 3 trên Omnicampus (Status: OK).
- [x] [Deadline: 2026-10-23 08:00] [Priority: P0] GCI World: HW3 for Session 4 (Pareto Analysis) - Đã nộp 提出済 (Đạt 3/3 điểm tối đa).
- [ ] [Deadline: 2026-09-26 23:59] [Priority: P1] Machine Learning: Cài đặt thuật toán Ridge và Lasso Regularization, phân tích hiện tượng Co-efficient Shrinkage trong [01_Regression](file:///D:/02_Learning_Knowledge/Machine_Learning/02_Supervised_Learning/01_Regression).
- [x] [Deadline: 2026-09-27 23:59] [Priority: P1] Python Master: Khởi chạy [launch_hub.py](file:///D:/02_Learning_Knowledge/Python_Master/launch_hub.py) và chọn giải bài tập theo từng chuyên đề Bảng B.
- [ ] [Deadline: 2026-09-28 23:59] [Priority: P1] Quantum Computing: Khởi chạy công cụ luyện tập katas qua CLI: python katas/qk.py list.
- [x] [Deadline: 2026-09-30 23:59] [Priority: P1] AMD AI Academy: Chạy bộ kiểm thử xác thực labs [verify_labs.py](file:///D:/02_Learning_Knowledge/AMD_AI_Academy_AI_Agents_101/03_Materials_Code/verify_labs.py) sau khi thiết lập môi trường Python 3.11+.
- [x] [Deadline: 2026-10-23 08:00] [Priority: P0] GCI World: Nộp Attendance Survey Buổi 4 trên Omnicampus (Hạn chót 2026-10-23 08:00 - Status: OK).
- [x] [Deadline: 2026-10-30 08:00] [Priority: P0] GCI World: Nộp Attendance Survey Buổi 5 trên Omnicampus (Hạn chót 2026-10-30 08:00 - Status: OK).
- [x] [Deadline: 2026-10-30 08:00] [Priority: P0] GCI World: Nộp HW4 for Session 5 trên Omnicampus (Hạn chót 2026-10-30 08:00) (Status: Đã nộp, người học xác nhận 2026-11-29).
- [x] [Deadline: 2026-11-06 08:00] [Priority: P0] GCI World: Nộp Attendance Survey Buổi 6 và HW5 for Session 6 trên Omnicampus (Hạn chót 2026-11-06 08:00) (Status: Đã nộp, người học xác nhận 2026-11-29).
- [x] [Deadline: 2026-11-19 08:00] [Priority: P0] GCI World: Nộp HW6 Session 8 (Feature Engineering) và hoàn thành Attendance Survey Buổi 8 (hạn survey 2026-11-19 18:00) trên Omnicampus (Status: Đã nộp, người học xác nhận 2026-11-29).
- [x] [Deadline: 2026-11-20 08:00] [Priority: P0] GCI World: Nộp In-class Competition (CSV) và `Competition (zip file)` trên Omnicampus (Hạn chót 2026-11-20 08:00) (Status: Đã nộp, người học xác nhận 2026-11-29).
- [x] [Deadline: 2026-11-26 08:00] [Priority: P0] GCI World: Nộp HW7 Session 9 (Marketing & Decile Analysis) và Attendance Survey Buổi 9 (hạn survey 2026-11-26 18:00) trên Omnicampus (Status: Đã nộp, người học xác nhận 2026-11-29).
- [ ] [Deadline: 2026-12-03 08:00] [Priority: P0] GCI World: Nộp HW8 Session 10 (SQL Quiz `submission.csv`) trên Omnicampus (Hạn chót 2026-12-03 08:00).

## Active Projects

### 1. GCI World 2026
- Directory: [GCI_World_2026_September](file:///D:/02_Learning_Knowledge/GCI_World_2026_September)
- Tasks: [TASKS.md](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/TASKS.md)
- Roadmap: [ROADMAP.md](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/roadmap/ROADMAP.md)
- Milestone: Master exploratory data analysis, Pareto/Decile analysis, Supervised Learning, Feature Engineering, Ensembling, and SQL.
- Checkpoint: HW1-HW7, Attendance Survey các buổi, In-class Competition và Final Assignment đã nộp (người học xác nhận 2026-11-29). Còn lại HW8 Session 10 (SQL Quiz) và các buổi học cuối đến 2026-12-17.
- Next Action: Giải 10 câu SQL của HW8 trong 04_Assignments/Homework_Session_10, tạo `submission.csv` và nộp trên Omnicampus trước 2026-12-03 08:00.
- Deadline: 2026-12-03 08:00
- Priority: P0

### 2. Machine Learning
- Directory: [Machine_Learning](file:///D:/02_Learning_Knowledge/Machine_Learning)
- Tasks: [TASKS.md](file:///D:/02_Learning_Knowledge/Machine_Learning/TASKS.md)
- Roadmap: [ROADMAP.md](file:///D:/02_Learning_Knowledge/Machine_Learning/Roadmaps/ROADMAP.md)
- Milestone: Master supervised learning algorithms, evaluation metrics, and cross-validation; then the AI Inference Systems track (Module 10, [10_Inference_Systems](file:///D:/02_Learning_Knowledge/Machine_Learning/10_Inference_Systems), added 2026-11-29) built on Module 9 LLM From Scratch.
- Checkpoint: Lộ trình v2 (2026-10-10) thay lịch cũ; practice_exercises.py mới làm dở bài 1.1/16; chưa có code hồi quy tuyến tính tự cài trong 01_Regression (task cũ đã tick nhưng chưa có file).
- Next Action: Buổi Thứ Sáu 2026-12-04 (60 phút): M1 + M2.1, tự cài hồi quy tuyến tính bằng normal equation và gradient descent trên StudentScore, khớp LinearRegression. Module 10 Inference bắt đầu Thứ Tư 2026-12-23 theo 10_Inference_Systems/polaris/schedule.json.
- Deadline: 2026-12-04 21:00
- Priority: P1

### 3. Python Master
- Directory: [Python_Master](file:///D:/02_Learning_Knowledge/Python_Master)
- Tasks: [TASKS.md](file:///D:/02_Learning_Knowledge/Python_Master/TASKS.md)
- Roadmap: [ROADMAP.md](file:///D:/02_Learning_Knowledge/Python_Master/Roadmaps/ROADMAP.md)
- Milestone: Chế độ duy trì nhẹ (từ 2026-11-29): 2 bài/tuần trong kho luyen_tap, không cộng dồn nợ bài. Ngân sách tổng 3-5 giờ/tuần (Roadmaps/MASTER_ROADMAP.md mục 0).
- Checkpoint: Kết thúc giai đoạn cày đề tập trung; nhịp 1 bài/ngày (từ 2026-10-12) không giữ được, hạ xuống 2 bài/tuần ngày 2026-11-29.
- Next Action: Giải 1 bài trong kho luyen_tap trong buổi Thứ Bảy 2026-12-05 (15 phút cuối buổi).
- Deadline: 2026-12-05 23:59
- Priority: P2

### 4. SWT302 Software Testing
- Directory: [SWT302](file:///D:/02_Learning_Knowledge/FPT_University/SWT302)
- Tasks: [TASKS.md](file:///D:/02_Learning_Knowledge/FPT_University/SWT302/TASKS.md)
- Roadmap: [README.md](file:///D:/02_Learning_Knowledge/FPT_University/SWT302/README.md)
- Milestone: Môn FPT Block 5 Fall 2026: 4 Lab (static testing SonarQube, unit test JUnit, system test, tool) và các bài PT trên lớp.
- Checkpoint: Lab2 unit test xong (người học xác nhận 2026-12-13); bài thuế TNCN có 10 test JUnit phủ 100% statement/decision. Lab4 bốc thăm: Nhóm 4, REST Assured, thuyết trình thứ 6.
- Next Action: Ôn PT2 tối 2026-12-13 theo 5 mục tự kiểm tra trong README mục PT2, luyện đề chẵn (mua gạo) trên giấy 30 phút.
- Deadline: 2026-12-14 07:30
- Priority: P0

## Decision Roulette Runner

- Windows Script: [roll_study.bat](file:///D:/02_Learning_Knowledge/roll_study.bat)
- macOS Script: [roll_study.command](file:///D:/02_Learning_Knowledge/roll_study.command)
- CLI Runner: `python D:/02_Learning_Knowledge/pick_today.py`

## Goal Mutation Protocol

| Event | Precondition | State Change | Post-Action |
| :--- | :--- | :--- | :--- |
| Set New Goal | User starts session or runs roulette | Status set to `In Progress` | Record Date, Subject, Target, and DoD. |
| DoD Achieved | Code runs, tests pass, DoD criteria met | Status set to `Completed` | Update subject `Checkpoint` and define `Next Action`. |
| Goal Blocked | Technical impediment or time exhaustion | Status set to `Paused` | Document blocker in subject `Checkpoint`. |

- Goal transitions to `Completed` MUST occur ONLY IF code runs, tests pass, and all DoD criteria are verified.
- Status MUST NEVER be marked `Completed` with failing tests or unverified criteria.

## Backlog

- [Data_Science_Zero_to_Hero](file:///D:/02_Learning_Knowledge/Data_Science_Zero_to_Hero): Khóa Data Science từ số 0 dùng chung cho người khác, người học ôn theo khi có slot (tạo 2026-11-30). Lộ trình 11 module đạt kiểm tra Polaris; slide Module 1-3 (6 bài) xong; Module 4-11 có đề cương, slide làm từng đợt.
- [Quantum_Computing](file:///D:/02_Learning_Knowledge/Quantum_Computing): Parked 2026-11-29 (ngân sách 3-5 giờ/tuần). Checkpoint lúc dừng: Lộ trình v2 (2026-10-10): 0/350 kata; qsim chưa bắt đầu (39 test); máy chưa cài qiskit; phase0 h_test, giao_thoa, bell_test đã chạy. 2026-12-11: làm lại lộ trình v3 bằng Polaris ([Roadmaps/ROADMAP.md](file:///D:/02_Learning_Knowledge/Quantum_Computing/Roadmaps/ROADMAP.md), 11 module, 55 giờ, chưa xếp lịch) và khóa học Aurora bài M1a-M3b ([05_Slides/quantum-computing-zero-to-hero](file:///D:/02_Learning_Knowledge/Quantum_Computing/05_Slides/quantum-computing-zero-to-hero/index.html)); bản cũ ở `_legacy/`. Khi mở lại: cài venv theo README, xếp lịch bằng polaris_schedule, học bài M1a.
- [AMD_AI_Academy_AI_Agents_101](file:///D:/02_Learning_Knowledge/AMD_AI_Academy_AI_Agents_101): Parked 2026-11-29 (ngân sách 3-5 giờ/tuần). Checkpoint lúc dừng: Hoàn thành bộ slide tương tác 31 slides cho Lab 1 (đạt 0 errors, 0 warnings trong aurora_audit, xuất PDF 6.5 MB, preview trên cổng 4747); tích hợp 2 vết chạy Mira (trace-regex-parse, trace-react-loop), 1 thẻ SRS Vega, 1 bài tập Order kéo thả, 1 bài tập Match ghép đôi, và bài tập Predict trích xuất code trực tiếp; tài liệu my_react_notes.md đầy đủ; 4 thẻ nhớ nạp vào Vega; verify_labs.py đạt 4/4 PASS. Việc tiếp theo khi mở lại: Lab 2 Tool Calling Agent.
- [React](file:///D:/02_Learning_Knowledge/React): Frontend engineering, component state sync, and custom hooks.
- [NodeJS](file:///D:/02_Learning_Knowledge/NodeJS), [PHP](file:///D:/02_Learning_Knowledge/PHP), [SQL](file:///D:/02_Learning_Knowledge/SQL): Backend APIs, database design, and query optimization.
- [Asembly](file:///D:/02_Learning_Knowledge/Asembly), [TestArm](file:///D:/02_Learning_Knowledge/TestArm): Low-level architecture and robotic arm control.
- [VAIC2026](file:///D:/02_Learning_Knowledge/VAIC2026), [VJAI_Hackathon_2026](file:///D:/02_Learning_Knowledge/VJAI_Hackathon_2026): AI competition projects and pipeline development.
- [UI-UX](file:///D:/02_Learning_Knowledge/UI-UX): Wireframing, interface prototyping, and design system tokens.
- Complete Backlog Catalog: Refer to [INDEX.md - Backlog Catalog](file:///D:/02_Learning_Knowledge/INDEX.md#5-parked-backlog-catalog-dormant-topics) for the full 22-subject catalog.
