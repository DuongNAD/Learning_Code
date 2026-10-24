---
title: "my_react_notes"
topic: "AMD_AI_Academy_AI_Agents_101"
created_at: "2026-10-11T15:38:14.644562"
source: "DeepTutor Portable MCP Server"
tags:
  - react
  - agents
  - amd-ai-academy
  - lab1
---

# Mổ Xẻ Kiến Trúc ReAct Agent Thuần Túy (Lab 1)

> **Tài liệu học tập & Phân tích chuyên sâu:** Lab 1 - Pure ReAct (Reason + Act) Agent from Scratch  
> **Khóa học:** AMD AI Academy - AI Agents 101  
> **Mã nguồn tham chiếu:** [01_pure_react_agent.py](file:///D:/02_Learning_Knowledge/AMD_AI_Academy_AI_Agents_101/03_Materials_Code/01_pure_react_agent.py)  
> **Slide tương tác:** [05_Slides/lab01_pure_react_agent/index.html](file:///D:/02_Learning_Knowledge/AMD_AI_Academy_AI_Agents_101/05_Slides/lab01_pure_react_agent/index.html) | [PDF Export](file:///D:/02_Learning_Knowledge/AMD_AI_Academy_AI_Agents_101/05_Slides/lab01_pure_react_agent/index.pdf)

---

## 1. Bản Chất của Mô Hình ReAct (Yao et al., 2022)

Trong mô hình ngôn ngữ lớn (LLM) thông thường:
- **Chain-of-Thought (CoT):** Mô hình tự sinh chuỗi suy luận nội tại. Nhược điểm: Bị ảo giác (hallucination), không cập nhật được dữ liệu thời gian thực và tính nhẩm số học rất kém.
- **Action-only (Tool Calling đơn thuần):** Gọi công cụ mà không có bước lập luận. Nhược điểm: Thiếu khả năng lập kế hoạch nhiều bước (multi-hop planning), không biết phân tích kết quả trả về từ công cụ để ra quyết định kế tiếp.

**ReAct (Reasoning + Acting)** tích hợp cả hai vào một chu trình phản hồi kín:
1. **Thought (Lập luận):** LLM phân tích trạng thái hiện tại, xác định mục tiêu con và quyết định xem cần tra cứu/tính toán gì tiếp theo.
2. **Action (Hành động):** LLM ra lệnh gọi một công cụ cụ thể với tham số xác định (`tool_name[arg]`).
3. **Observation (Quan sát):** Môi trường bên ngoài (Python runtime) thực thi công cụ và chèn kết quả thực tế trở lại ngữ cảnh của LLM.
4. **Final Answer (Kết luận):** Khi Observation đã cung cấp đủ dữ kiện, LLM tổng hợp lời giải đáp cuối cùng cho người dùng mà không gọi thêm công cụ.

---

## 2. Sơ Đồ Luồng Hoạt Động (Mermaid Architecture)

```mermaid
flowchart TD
    Start([1. Người dùng gửi câu hỏi Question]) --> InitPrompt[Ghép System Prompt + Lịch sử hội thoại]
    InitPrompt --> LLMCall[LLM sinh phản hồi: Thought + Action hoặc Final Answer]
    LLMCall --> Parser{ReActParser.parse}
    
    Parser -- "Bắt gặp Final Answer" --> Done([Trả về Final Answer thành công])
    
    Parser -- "Bắt gặp Action: tool[arg]" --> GuardCheck{step < max_steps?}
    
    GuardCheck -- "Vượt quá max_steps" --> MaxErr([Cắt vòng lặp: Buộc dừng do quá số bước])
    GuardCheck -- "Còn trong ngưỡng an toàn" --> ToolLookup{tool có trong danh mục TOOLS?}
    
    ToolLookup -- "Có (Valid Tool)" --> ExecTool[Thực thi hàm Python: tools[tool_name]]
    ToolLookup -- "Không (Invalid Tool)" --> GenErr[Tạo thông báo lỗi: Error: Tool not found kèm list tools]
    
    ExecTool --> Feedback[Chèn kết quả vào Observation]
    GenErr --> Feedback
    
    Feedback --> AppendHistory[Cập nhật Thought + Action + Observation vào History]
    AppendHistory --> NextTurn[Tăng step += 1]
    NextTurn --> InitPrompt
```

---

## 3. Mổ Xẻ 3 Thành Phần Cốt Tử

### 3.1 Thành phần 1: Prompt Template (Khuôn Mẫu Ép Định Dạng)
LLM bản chất là mô hình sinh văn bản tự do. Để hệ điều hành có thể bắt được lệnh gọi hàm từ văn bản thô, System Prompt bắt buộc phải:
- Khai báo danh mục công cụ rõ ràng (`calculate[expr]`, `lookup_hardware[query]`, `search_knowledge_base[query]`).
- Đưa ra định dạng một chiều nghiêm ngặt:
  ```text
  Question: ...
  Thought: ...
  Action: tool_name[tool_argument]
  Observation: ...
  Final Answer: ...
  ```
- Định nghĩa điều kiện dừng: Khi đã đủ dữ kiện, phải xuất `Final Answer:` thay vì tiếp tục `Action:`.

### 3.2 Thành phần 2: Regex Output Parser (Bóc Tách Dữ Liệu)
Mã nguồn tại [ReActParser](file:///D:/02_Learning_Knowledge/AMD_AI_Academy_AI_Agents_101/03_Materials_Code/01_pure_react_agent.py#L129-L161) giải quyết bài toán độc lập hoàn toàn với JSON Mode của OpenAI/Claude:
- **Ưu tiên kiểm tra Final Answer trước:**
  ```python
  ans_match = re.search(r"Final Answer:\s*(.+)", text, re.DOTALL | re.IGNORECASE)
  ```
  Nếu có `Final Answer`, ngắt ngay vòng lặp để tránh gọi dư thừa.
- **Trích xuất lệnh Action kèm đối số:**
  ```python
  action_bracket = re.search(r"Action:\s*([a-zA-Z0-9_]+)\s*[\[\(](.*?)[\]\)]", text, re.DOTALL | re.IGNORECASE)
  ```
  Bắt chuẩn cú pháp `tool_name[arg]` hoặc `tool_name(arg)` bất kể dấu xuống dòng hay khoảng trắng thừa.
- **Dung sai định dạng dòng phụ:**
  Hỗ trợ bắt cả dạng phân tách 2 dòng (`Action: tool` và `Action Input: arg`).

### 3.3 Thành phần 3: Execution Loop & Chốt Chặn An Toàn (Guardrails)
Trong hàm [ReActAgent.run](file:///D:/02_Learning_Knowledge/AMD_AI_Academy_AI_Agents_101/03_Materials_Code/01_pure_react_agent.py#L242-L305):
- **Chặn lặp vô tận (Infinite Loop Guardrail):**
  ```python
  for step in range(1, self.max_iterations + 1):
  ```
  Ngăn chặn triệt để trường hợp LLM bế tắc, lặp lại cùng một câu hỏi hoặc liên tục gọi tool sai khiến treo server và cạn kiệt token.
- **Kỹ thuật Error Feedback Injection:**
  Khi LLM hallucinate ra một công cụ không tồn tại (ví dụ: `Action: web_search["AMD"]`):
  ```python
  if tool_name not in TOOLS:
      observation = f"Error: Tool '{tool_name}' does not exist. Available: {list(TOOLS.keys())}"
  ```
  Hệ thống **không raise exception** làm sập ứng dụng. Thay vào đó, chuỗi lỗi và danh sách tool hợp lệ được bơm ngược lại vào `Observation`. Ở turn kế tiếp, LLM đọc `Observation` này và tự động sửa sai (Self-Correction).
- **Tính toán an toàn (Safe Math Evaluation):**
  Hàm `tool_calculate` lọc whitelist ký tự (`0123456789+-*/(). %e`) và chạy `eval(..., {"__builtins__": None})` để chống Remote Code Execution (RCE).

---

## 4. Debug Trace Chi Tiết: Bài Toán Cụm 8 Node AMD APU vs Apple M3

- **Câu hỏi:** So sánh năng lực tính toán NPU giữa cụm 8 chip AMD Ryzen AI 9 HX 370 với vi xử lý Apple M3.
- **Turn 1 (Tra cứu phần cứng AMD):**
  - `Thought 1`: Cần tra cứu NPU TOPS của AMD Ryzen AI 9 HX 370.
  - `Action 1`: `lookup_hardware[Ryzen AI 9 HX 370]`
  - `Observation 1`: Trả về thông số `50 NPU TOPS` (XDNA 2 NPU).
- **Turn 2 (Tính toán tổng cụm 8 node):**
  - `Thought 2`: Đã có 50 TOPS, cần tính tổng 8 APUs: `8 * 50`.
  - `Action 2`: `calculate[8 * 50]`
  - `Observation 2`: `400`
- **Turn 3 (So sánh tỷ số với Apple M3):**
  - `Thought 3`: Apple M3 có 18 NPU TOPS, cần tính tỷ số: `400 / 18`.
  - `Action 3`: `calculate[400 / 18]`
  - `Observation 3`: `22.2222`
- **Turn 4 (Tổng hợp kết luận):**
  - `Thought 4`: Đã có đầy đủ dữ kiện phần cứng và kết quả tính toán số học.
  - `Final Answer`: Cụm 8 APU Ryzen AI 9 HX 370 đạt 400 NPU TOPS, gấp xấp xỉ 22.22 lần so với Apple M3 (18 NPU TOPS).

---

## 5. Câu Hỏi Tự Đánh Giá Socratic (Retention Checks)

1. **Câu hỏi 1:** Nếu một Agent không có `max_steps` và người dùng hỏi một bài toán mà công cụ luôn trả về `Error: Timeout`, điều gì sẽ xảy ra?
   - *Phản hồi cốt lõi:* Agent sẽ rơi vào vòng lặp vô hạn, liên tục sinh `Thought` và gọi lại `Action` đó cho đến khi tràn bộ nhớ ngữ cảnh (Context Window Limit) hoặc cạn kiệt ngân sách API credit.
2. **Câu hỏi 2:** Tại sao ReAct Agent lại vượt trội hơn LLM sinh trực tiếp trong các bài toán kế toán, kỹ thuật và phân tích tài chính?
   - *Phản hồi cốt lõi:* Vì LLM không có khả năng tính toán tất định. ReAct phân tách vai trò: LLM đóng vai trò "Bộ não định tuyến & lập luận", còn Python Engine đảm nhiệm vai trò "Đôi bàn tay thực thi tính toán chính xác 100%".
