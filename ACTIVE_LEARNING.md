---
document_type: active_learning_hub
version: 2.1.0
last_updated: 2026-10-10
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
- Date: 2026-10-11
- Subject: AMD AI Academy - AI Agents 101
- Target: Tái cấu trúc và nâng cấp bộ slide Aurora Keynote cho Lab 1 Pure ReAct Agent (đáp ứng trọn vẹn Aurora Audit: code verbatim, memory palace, predict slide, recall walk); mổ xẻ 3 thành phần cốt tử (Prompt template, Regex Parser, Execution Loop với max_steps guardrail); tạo tài liệu my_react_notes.md và nạp thẻ ôn tập FSRS vào Vega.
- Definition of Done (DoD): verify_labs.py đạt 4/4 PASS; slide lab01_pure_react_agent vượt qua aurora_audit (0 errors, 0 warnings) và xuất PDF; my_react_notes.md hoàn chỉnh với sơ đồ Mermaid và phân tích lỗi; 4 flashcards được nạp vào vega.
- Status: Completed
- Deadline: 2026-10-17 23:59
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
- [ ] [Deadline: 2026-10-30 08:00] [Priority: P0] GCI World: Nộp HW4 for Session 5 trên Omnicampus (Hạn chót 2026-10-30 08:00).

## Active Projects

### 1. GCI World 2026
- Directory: [GCI_World_2026_September](file:///D:/02_Learning_Knowledge/GCI_World_2026_September)
- Tasks: [TASKS.md](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/TASKS.md)
- Roadmap: [ROADMAP.md](file:///D:/02_Learning_Knowledge/GCI_World_2026_September/roadmap/ROADMAP.md)
- Milestone: Master exploratory data analysis, Pareto/Decile analysis, Supervised Learning, and Model Evaluation.
- Checkpoint: HW1, HW2, HW3 đều đạt 3.0/3.0; Attendance Survey Sessions 1, 2, 3, 4 OK; đã đồng bộ toàn bộ học liệu mới trên Google Drive (Session 5, Session 6, Competition Home Credit hạn 2026-11-20 08:00, Final Assignment Telecom PoC hạn 2026-11-28 18:30, Office Hours) và khởi tạo xong workspace HW4, HW5, Competition, Final Assignment.
- Next Action: Hoàn thành Attendance Survey Buổi 5 (hạn 2026-10-29 18:00), giải quyết HW4 Session 5 Simple Linear Regression (hạn 2026-10-30 18:00) và HW5 Session 6 Pipeline Cross-Validation (hạn 2026-11-05 18:00).
- Deadline: 2026-10-29 18:00
- Priority: P0

### 2. Machine Learning
- Directory: [Machine_Learning](file:///D:/02_Learning_Knowledge/Machine_Learning)
- Tasks: [TASKS.md](file:///D:/02_Learning_Knowledge/Machine_Learning/TASKS.md)
- Roadmap: [ROADMAP.md](file:///D:/02_Learning_Knowledge/Machine_Learning/Roadmaps/ROADMAP.md)
- Milestone: Master supervised learning algorithms, evaluation metrics, and cross-validation.
- Checkpoint: Lộ trình v2 (2026-10-10) thay lịch cũ; practice_exercises.py mới làm dở bài 1.1/16; chưa có code hồi quy tuyến tính tự cài trong 01_Regression (task cũ đã tick nhưng chưa có file).
- Next Action: M1 + M2.1 (tuần 1): tự cài hồi quy tuyến tính bằng normal equation và gradient descent trên StudentScore, khớp LinearRegression.
- Deadline: 2026-10-18 21:00
- Priority: P1

### 3. Python Master
- Directory: [Python_Master](file:///D:/02_Learning_Knowledge/Python_Master)
- Tasks: [TASKS.md](file:///D:/02_Learning_Knowledge/Python_Master/TASKS.md)
- Roadmap: [ROADMAP.md](file:///D:/02_Learning_Knowledge/Python_Master/Roadmaps/ROADMAP.md)
- Milestone: Chế độ duy trì vi mô (Micro-Habit Maintenance): Mỗi ngày 1 bài từ tuần tới (2026-10-12), cộng dồn nợ bài nếu nghỉ.
- Checkpoint: Kết thúc giai đoạn cày đề tập trung; chuyển giao thức sang luyện duy trì vi mô 1 bài/ngày.
- Next Action: Bắt đầu từ thứ Hai (2026-10-12): Mỗi ngày giải 1 bài trong kho luyen_tap, theo dõi số bài nợ tích lũy.
- Deadline: 2026-10-12 23:59
- Priority: P2

### 4. Quantum Computing
- Directory: [Quantum_Computing](file:///D:/02_Learning_Knowledge/Quantum_Computing)
- Tasks: [TASKS.md](file:///D:/02_Learning_Knowledge/Quantum_Computing/TASKS.md)
- Roadmap: [ROADMAP.md](file:///D:/02_Learning_Knowledge/Quantum_Computing/Roadmaps/ROADMAP.md)
- Milestone: Execute quantum circuit simulations and foundational katas.
- Checkpoint: Lộ trình v2 (2026-10-10): 0/350 kata; qsim chưa bắt đầu (39 test); máy chưa cài qiskit; phase0 h_test, giao_thoa, bell_test đã chạy.
- Next Action: Tạo venv ngoài SSD, cài qiskit 2.5.1 và qiskit-aer 0.17.2 từ requirements.txt, chạy python katas/qk.py status, bắt đầu M1.
- Deadline: 2026-10-18 21:00
- Priority: P2

### 5. AMD AI Academy - AI Agents 101
- Directory: [AMD_AI_Academy_AI_Agents_101](file:///D:/02_Learning_Knowledge/AMD_AI_Academy_AI_Agents_101)
- Tasks: [TASKS.md](file:///D:/02_Learning_Knowledge/AMD_AI_Academy_AI_Agents_101/TASKS.md)
- Roadmap: [ROADMAP.md](file:///D:/02_Learning_Knowledge/AMD_AI_Academy_AI_Agents_101/04_Roadmaps/ROADMAP.md)
- Milestone: Implement autonomous agent patterns, function calling, and tool-use workflows.
- Checkpoint: Hoàn thành bộ slide tương tác 31 slides cho Lab 1 (đạt 0 errors, 0 warnings trong aurora_audit, xuất PDF 6.5 MB, preview trên cổng 4747); tích hợp 2 vết chạy Mira (trace-regex-parse, trace-react-loop), 1 thẻ SRS Vega, 1 bài tập Order kéo thả, 1 bài tập Match ghép đôi, và bài tập Predict trích xuất code trực tiếp; tài liệu my_react_notes.md đầy đủ; 4 thẻ nhớ nạp vào Vega; verify_labs.py đạt 4/4 PASS.
- Next Action: Bắt đầu nghiên cứu và thực hành Lab 2: Tool Calling Agent (Function Calling với JSON Schema và cơ chế Dispatcher).
- Deadline: 2026-10-17 23:59
- Priority: P2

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

- [React](file:///D:/02_Learning_Knowledge/React): Frontend engineering, component state sync, and custom hooks.
- [NodeJS](file:///D:/02_Learning_Knowledge/NodeJS), [PHP](file:///D:/02_Learning_Knowledge/PHP), [SQL](file:///D:/02_Learning_Knowledge/SQL): Backend APIs, database design, and query optimization.
- [Asembly](file:///D:/02_Learning_Knowledge/Asembly), [TestArm](file:///D:/02_Learning_Knowledge/TestArm): Low-level architecture and robotic arm control.
- [VAIC2026](file:///D:/02_Learning_Knowledge/VAIC2026), [VJAI_Hackathon_2026](file:///D:/02_Learning_Knowledge/VJAI_Hackathon_2026): AI competition projects and pipeline development.
- [UI-UX](file:///D:/02_Learning_Knowledge/UI-UX): Wireframing, interface prototyping, and design system tokens.
- Complete Backlog Catalog: Refer to [INDEX.md - Backlog Catalog](file:///D:/02_Learning_Knowledge/INDEX.md#5-parked-backlog-catalog-dormant-topics) for the full 22-subject catalog.
