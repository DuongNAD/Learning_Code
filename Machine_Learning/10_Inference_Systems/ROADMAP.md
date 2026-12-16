# Lộ trình AI Inference Systems - Module 10 của Machine Learning (phiên bản 1.0, cập nhật 2026-11-29)

> Hiểu và đo được chi phí phục vụ một LLM, rồi tự tay giảm độ trễ và chi phí trên chính máy của mình (Apple M5 32 GB, PC RTX 5060 Ti 16 GB), kết thúc bằng một báo cáo benchmark tái lập được.. File: `ROADMAP.md`. Nguồn sự thật (source of truth): ../09_LLM_From_Scratch/01_Hands_On_Practice/Stage_02_Attention, arXiv 2309.06180 (vLLM PagedAttention), arXiv 2205.14135 (FlashAttention), arXiv 2211.17192 (Speculative Decoding), llama.cpp tools/llama-bench.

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

1. Giải thích được prefill và decode khác nhau thế nào và tính tay kích thước KV cache cùng cường độ tính toán (arithmetic intensity) của một mô hình cụ thể. (Kiểm tra: Bảng tính KV cache cho một mô hình GGUF chạy trên máy, sai khác dưới 10% so với dung lượng KV cache mà llama.cpp in ra khi nạp mô hình.)
2. Đo đúng phương pháp TTFT, ITL, tốc độ prefill và decode trên máy mình và giải thích kết quả bằng mô hình roofline. (Kiểm tra: Notebook benchmark có ít nhất 3 lần lặp cho mỗi cấu hình, ghi phiên bản phần mềm và phần cứng, và một đoạn giải thích tốc độ decode bằng băng thông bộ nhớ.)
3. Tự cài đặt từ đầu bằng NumPy các cơ chế cốt lõi: vòng decode có KV cache, attention theo khối với online softmax, và speculative sampling. (Kiểm tra: Bộ pytest so khớp với cài đặt tham chiếu: sai số tuyệt đối dưới 1e-5 cho attention, và output của vòng decode có KV cache trùng khớp token với vòng decode không cache.)
4. Chọn được mức lượng tử hóa và cấu hình serving (batching, prefix caching, chunked prefill) dựa trên số đo chất lượng, tốc độ và bộ nhớ. (Kiểm tra: Bảng so sánh ít nhất 3 mức lượng tử hóa của cùng một mô hình theo perplexity, tokens/s và bộ nhớ, kèm kết luận chọn mức nào cho máy 32 GB.)
5. Dựng một AI gateway nhỏ đứng trước llama-server với routing, fallback, rate limit, cache và đo TTFT/ITL. (Kiểm tra: Test chaos tắt backend chính trong lúc chạy tải mà mọi request vẫn trả lời qua fallback, và gateway xuất được phân vị p50/p95 của TTFT và ITL.)
6. Công bố một báo cáo benchmark và phân tích chi phí trên mỗi token cho hệ thống tự dựng, dùng làm portfolio. (Kiểm tra: README công khai có phương pháp đo, lệnh tái lập, bảng kết quả và phép tính chi phí trên một triệu token.)

### 2.2 Bản đồ module

```mermaid
flowchart TD
    M1["M1 M1 - Transformer nhìn từ phía inference: prefill và decode"] --> M2["M2 M2 - Đo trước, tối ưu sau: roofline và benchmark trên Apple M5"]
    M1["M1 M1 - Transformer nhìn từ phía inference: prefill và decode"] --> M3["M3 M3 - KV cache: kích thước, GQA và vòng decode có cache"]
    M2["M2 M2 - Đo trước, tối ưu sau: roofline và benchmark trên Apple M5"] --> M4["M4 M4 - Lượng tử hóa: INT8, INT4, GPTQ, AWQ và GGUF"]
    M3["M3 M3 - KV cache: kích thước, GQA và vòng decode có cache"] --> M5["M5 M5 - Serving: batching, PagedAttention, prefix caching, chunked prefill"]
    M3["M3 M3 - KV cache: kích thước, GQA và vòng decode có cache"] --> M6["M6 M6 - Speculative decoding: sinh nhiều token mỗi lượt"]
    M1["M1 M1 - Transformer nhìn từ phía inference: prefill và decode"] --> M7["M7 M7 - Kernel: FlashAttention, online softmax và Triton"]
    M3["M3 M3 - KV cache: kích thước, GQA và vòng decode có cache"] --> M7["M7 M7 - Kernel: FlashAttention, online softmax và Triton"]
    M5["M5 M5 - Serving: batching, PagedAttention, prefix caching, chunked prefill"] --> M8["M8 M8 - Song song hóa và tách prefill/decode"]
    M2["M2 M2 - Đo trước, tối ưu sau: roofline và benchmark trên Apple M5"] --> M9["M9 M9 - AI gateway, quan sát và chi phí trên mỗi token"]
    M5["M5 M5 - Serving: batching, PagedAttention, prefix caching, chunked prefill"] --> M9["M9 M9 - AI gateway, quan sát và chi phí trên mỗi token"]
```

### 2.3 Kiến thức nền cần có

Python và NumPy vững (shape, broadcasting, matmul), hiểu causal self-attention ở mức Stage 02 của 09_LLM_From_Scratch, biết chạy lệnh trong terminal. Chưa cần CUDA: phần GPU NVIDIA chỉ xuất hiện ở bài Thử thách của M7 và M8.

**Tự kiểm tra nhanh** (sai từ 2 câu thì ôn nền trước khi vào M1)
1. Q có shape (B, T, d), K có shape (B, T, d). Q @ K.transpose(-2, -1) có shape gì?
2. softmax([0, 0]) bằng bao nhiêu?
3. Một mảng float16 có 1024 x 1024 phần tử chiếm bao nhiêu byte?

<details><summary>Đáp án</summary>

1. (B, T, T)
2. [0.5, 0.5]
3. 1024 * 1024 * 2 = 2 097 152 byte, tức 2 MiB.

</details>

### 2.4 Ngân sách thời gian

Khóa học ước lượng tổng cộng khoảng 42 giờ học. Với nhịp độ 2 giờ/tuần, lộ trình kéo dài khoảng 21 tuần. Ngân sách tổng của người học là 3-5 giờ/tuần (Roadmaps/MASTER_ROADMAP.md mục 0). Module 10 dùng khoảng 2 giờ/tuần từ 2026-12-21, sau khi GCI kết thúc; phần còn lại dành cho Machine Learning cốt lõi và Python Master.

## 3. Trạng thái hiện tại và lịch

### 3.1 Bạn đang ở đây

Chưa bắt đầu. Khởi động 2026-12-21 với M1; trước đó chỉ cần cài sẵn llama.cpp (đã có llama-bench và llama-server trên Mac) và chọn một mô hình GGUF nhỏ.

### 3.2 Lịch theo tuần

| Tuần | Buổi | Module | Sản phẩm / DoD | Hạn |
|---|---|---|---|---|
| 1 | Tư 12-23 (60'), Bảy 12-26 (60') | M1 | test_attention.py pass; đồ thị thời gian theo n có dạng gần bậc hai và có 3 câu giải thích trong notes.md. |  |
| 2 | Tư 12-30 (60'), Bảy 2027-01-02 (60') | M1 | test_attention.py pass; đồ thị thời gian theo n có dạng gần bậc hai và có 3 câu giải thích trong notes.md. | 2027-01-02 (M1) |
| 3 | Tư 2027-01-06 (60'), Bảy 2027-01-09 (60') | M2 | Bảng pp và tg kèm độ lệch chuẩn, phiên bản llama.cpp, cấu hình máy, và đoạn so sánh với con số dự đoán ở phần Khởi động. |  |
| 4 | Tư 2027-01-13 (60'), Bảy 2027-01-16 (60') | Ôn xen kẽ 1; M2 | Bảng pp và tg kèm độ lệch chuẩn, phiên bản llama.cpp, cấu hình máy, và đoạn so sánh với con số dự đoán ở phần Khởi động. |  |
| 5 | Tư 2027-01-20 (60'), Bảy 2027-01-23 (60') | M2; M3 | Bảng pp và tg kèm độ lệch chuẩn, phiên bản llama.cpp, cấu hình máy, và đoạn so sánh với con số dự đoán ở phần Khởi động. | 2027-01-20 (M2) |
| 6 | Tư 2027-01-27 (60'), Bảy 2027-01-30 (60') | M3 | 64 token sinh ra trùng khớp giữa hai hàm; đồ thị thời gian theo n cho thấy bản có cache gần tuyến tính. |  |
| 7 | Tư 2027-02-03 (60'), Bảy 2027-02-06 (60') | M3 | 64 token sinh ra trùng khớp giữa hai hàm; đồ thị thời gian theo n cho thấy bản có cache gần tuyến tính. | 2027-02-06 (M3) |
| 8 | Tư 2027-02-10 (60'), Bảy 2027-02-13 (60') | Ôn xen kẽ 2; M4 | pytest kiểm sai số mỗi phần tử không vượt quá nửa scale; bảng MSE bốn cấu hình và một đoạn giải thích tác động của outlier. |  |
| 9 | Tư 2027-02-17 (60'), Bảy 2027-02-20 (60') | M4 | pytest kiểm sai số mỗi phần tử không vượt quá nửa scale; bảng MSE bốn cấu hình và một đoạn giải thích tác động của outlier. |  |
| 10 | Tư 2027-02-24 (60'), Bảy 2027-02-27 (60') | M4 | pytest kiểm sai số mỗi phần tử không vượt quá nửa scale; bảng MSE bốn cấu hình và một đoạn giải thích tác động của outlier. | 2027-02-27 (M4) |
| 11 | Tư 2027-03-03 (60'), Bảy 2027-03-06 (60') | M5 | pytest kiểm cấp phát, giải phóng và chia sẻ tiền tố đúng; bảng lãng phí hai cách cấp phát. |  |
| 12 | Tư 2027-03-10 (60'), Bảy 2027-03-13 (60') | Ôn xen kẽ 3; M5 | pytest kiểm cấp phát, giải phóng và chia sẻ tiền tố đúng; bảng lãng phí hai cách cấp phát. |  |
| 13 | Tư 2027-03-17 (60'), Bảy 2027-03-20 (60') | M5 | pytest kiểm cấp phát, giải phóng và chia sẻ tiền tố đúng; bảng lãng phí hai cách cấp phát. |  |
| 14 | Tư 2027-03-24 (60'), Bảy 2027-03-27 (60') | M5; M6 | pytest kiểm cấp phát, giải phóng và chia sẻ tiền tố đúng; bảng lãng phí hai cách cấp phát. | 2027-03-24 (M5) |
| 15 | Tư 2027-03-31 (60'), Bảy 2027-04-03 (60') | M6 | pytest kiểm tần suất lệch p_target dưới 0.01 cho mọi token. |  |
| 16 | Tư 2027-04-07 (60'), Bảy 2027-04-10 (60') | Ôn xen kẽ 4; M6 | pytest kiểm tần suất lệch p_target dưới 0.01 cho mọi token. | 2027-04-10 (M6) |
| 17 | Tư 2027-04-14 (60'), Bảy 2027-04-17 (60') | M7 | pytest pass với atol 1e-5; bảng số lần đọc theo kích thước khối. |  |
| 18 | Tư 2027-04-21 (60'), Bảy 2027-04-24 (60') | M7 | pytest pass với atol 1e-5; bảng số lần đọc theo kích thước khối. |  |
| 19 | Tư 2027-04-28 (60'), Bảy 2027-05-01 (60') | M7 | pytest pass với atol 1e-5; bảng số lần đọc theo kích thước khối. | 2027-05-01 (M7) |
| 20 | Tư 2027-05-05 (60'), Bảy 2027-05-08 (60') | Ôn xen kẽ 5; M8 | pytest pass với atol 1e-6. |  |
| 21 | Tư 2027-05-12 (60'), Bảy 2027-05-15 (60') | M8 | pytest pass với atol 1e-6. | 2027-05-15 (M8) |
| 22 | Tư 2027-05-19 (60'), Bảy 2027-05-22 (60') | M9 | Test chaos pass (mọi request trả lời qua fallback); gateway in p50/p95 của TTFT và ITL. |  |
| 23 | Tư 2027-05-26 (60'), Bảy 2027-05-29 (60') | M9 | Test chaos pass (mọi request trả lời qua fallback); gateway in p50/p95 của TTFT và ITL. |  |
| 24 | Tư 2027-06-02 (60'), Bảy 2027-06-05 (60') | Ôn xen kẽ 6; M9 | Test chaos pass (mọi request trả lời qua fallback); gateway in p50/p95 của TTFT và ITL. | 2027-06-05 (M9) |

## 4. Các module

### Module M1 - M1 - Transformer nhìn từ phía inference: prefill và decode (ước lượng: 4 giờ)

**Vì sao học:** Mọi kỹ thuật tối ưu inference phía sau đều xuất phát từ hai sự thật: sinh văn bản là tuần tự từng token, và hai pha prefill, decode dùng phần cứng rất khác nhau. Hiểu chúng trên chính code attention của khóa ML thì các module sau chỉ là hệ quả.

**Đầu ra (làm được sau module):**
- [O1] Giải thích bằng lời và bằng số đo vì sao prefill dùng nhiều compute còn decode thì không, trên code attention của Stage 02.
- [O3] Chỉ ra chỗ chi phí bậc hai khi sinh văn bản không có cache bằng một đồ thị thời gian theo số token sinh ra.

**Kiến thức cốt lõi**
- **[Khóa học]** Causal self-attention tính q @ k^T chia cho căn bậc hai của head_size, che tương lai bằng ma trận tam giác dưới, softmax rồi nhân với V; ma trận trọng số có shape (B, T, T).
- **[Khóa học]** Một request gồm prefill (xử lý cả prompt, sinh token đầu) và decode (sinh từng token); giải mã K token cần K lần chạy mô hình nối tiếp.
- **[Khóa học]** Prefill làm bão hòa compute, decode dùng compute thấp vì mỗi request chỉ xử lý một token mỗi lượt, nên batching đặc biệt có lợi cho decode.
- **[Khóa học]** Thời gian và bộ nhớ của attention tăng theo bình phương độ dài chuỗi.
- **[Khóa học]** Sinh không cache phải chạy lại cả tiền tố nên câu trả lời n token tốn O(n^2); vì key và value cũ không đổi, giữ chúng lại đưa chi phí về O(n).

**Hiểu lầm và lỗi hay gặp:**
- "Prefill và decode giống nhau, chỉ khác số token." -> Prefill đưa cả prompt vào một lượt song song nên nặng về tính toán; decode mỗi lượt một token nên nặng về đọc bộ nhớ. Vì vậy hai pha cần đo và tối ưu riêng.
- "Ở bước decode chỉ cần đưa token mới vào Head.forward là đủ." -> Nếu chỉ đưa token mới mà không có cache, token đó không nhìn thấy các token trước; phải đưa cả tiền tố hoặc dùng KV cache.

**Tài liệu**
- src/models/attention.py - Head.forward (20 phút) - Đọc dòng 38-61, ghi shape từng biến vào vở
- [Sarathi-Serve - Abstract và Sec. 2 (prefill vs decode)](https://arxiv.org/abs/2403.02310) (25 phút) - Chỉ đọc phần mô tả hai pha
- [FlashAttention - Abstract và Sec. 2.2 (attention chuẩn)](https://arxiv.org/abs/2205.14135) (25 phút) - Để thấy vì sao attention bậc hai theo độ dài

**Thực hành**
- Khởi động (15 phút): Trước khi chạy test_attention.py của Stage 02, ghi vào vở shape của attn_weights khi T = 1 và khi T = 512, và đoán số phép nhân của q @ k^T trong mỗi trường hợp.. DoD: Bảng dự đoán ghi trước khi chạy; mọi chênh lệch với kết quả thật được ghi vào Sổ lỗi..
- Cốt lõi (120 phút): Hoàn thành exercise_attention.py của Stage_02_Attention cho tới khi test_attention.py pass, rồi viết bench_nocache.py đo thời gian sinh greedy không cache với mô hình nhỏ của khóa cho n = 32, 64, 128, 256 token.. DoD: test_attention.py pass; đồ thị thời gian theo n có dạng gần bậc hai và có 3 câu giải thích trong notes.md..
- Thử thách (45 phút): Tính tay FLOPs của một lượt prefill T token so với T lượt decode một token (không cache và có cache), rồi kiểm bằng số đo của bench_nocache.py.. DoD: Bảng công thức FLOPs ba trường hợp và một đoạn so sánh với số đo..

**Tự kiểm tra**
1. (Dự đoán) Ở bước decode, nếu đưa vào Head.forward một x có shape (1, 1, C) chỉ gồm token mới và không có cache, attn_weights có shape gì và vì sao kết quả sai?
2. (Giải thích) Vì sao prefill bão hòa compute còn decode thì không?
3. (Áp dụng) Không dùng speculative decoding, sinh 200 token sau prompt cần bao nhiêu lượt chạy mô hình nối tiếp ở pha decode?
4. (Giải thích) Vì sao sinh n token không cache tốn O(n^2)?

<details><summary>Đáp án</summary>

1. Shape (1, 1, 1). Token mới chỉ attend vào chính nó vì k và v được tính từ x hiện tại, nên nó không thấy ngữ cảnh trước đó.
2. Prefill xử lý mọi token của prompt song song nên mỗi lần đọc trọng số được dùng cho rất nhiều phép tính; decode chỉ xử lý một token mỗi request mỗi lượt nên lượng tính trên mỗi byte đọc rất thấp.
3. Khoảng 200 lượt (token đầu tiên ra từ lượt prefill, nên chính xác là 199 lượt decode sau prefill). Mỗi token phụ thuộc token trước nên không chạy song song được.
4. Ở bước t phải chạy lại cả t token của tiền tố; cộng từ 1 đến n cho tổng cỡ n^2/2 lượt xử lý token.

</details>

**Checkpoint:** [ ] test_attention.py của Stage 02 pass; [ ] Đồ thị thời gian sinh không cache theo n và 3 câu giải thích; [ ] Đạt ít nhất 3/4 câu tự kiểm tra không mở tài liệu

### Module M2 - M2 - Đo trước, tối ưu sau: roofline và benchmark trên Apple M5 (ước lượng: 4 giờ)

**Vì sao học:** Tối ưu mà không đo là đoán mò. Roofline cho biết trần lý thuyết, llama-bench và llama-server cho biết thực tế; khoảng cách giữa hai con số là chỗ để làm việc.

**Đầu ra (làm được sau module):**
- [O2] Chạy llama-bench cho prompt processing và text generation với ít nhất 3 lần lặp, ghi phiên bản phần mềm và phần cứng.
- [O1] Tính cường độ tính toán của một bước decode và đặt nó lên roofline của Apple M5 để giải thích tốc độ decode.

**Kiến thức cốt lõi**
- **[Mở rộng]** Cường độ tính toán I là FLOPs chia cho số byte di chuyển.
- **[Mở rộng]** Roofline: hiệu năng đạt được bằng min(hiệu năng đỉnh, băng thông đỉnh nhân I); kernel bị giới hạn bởi bộ nhớ khi I nhỏ hơn điểm ridge.
- **[Khóa học]** Mỗi bước decode phải đọc toàn bộ tham số mô hình từ bộ nhớ, nên tốc độ decode chủ yếu do băng thông bộ nhớ quyết định.
- **[Khóa học]** llama-bench đo riêng pp (prefill) và tg (decode), lặp lại nhiều lần và báo trung bình kèm độ lệch chuẩn; mặc định `-r 5`, `-p 512`, `-n 128`.
- **[Khóa học]** TTFT đo pha prefill, TPOT (hay ITL) đo pha decode; ứng dụng thường đặt yêu cầu riêng cho từng pha.

**Hiểu lầm và lỗi hay gặp:**
- "Một con số tokens/s là đủ để mô tả tốc độ của mô hình." -> Báo cáo riêng pp và tg, vì chúng đo hai pha có nút thắt khác nhau.
- "Chạy benchmark một lần là đủ tin." -> Lặp lại (cờ -r), báo độ lệch chuẩn, ghi phiên bản llama.cpp và trạng thái máy (cắm sạc, không chạy app nặng).

**Tài liệu**
- [llama-bench README](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md) (30 phút) - Đọc Syntax, mục pp/tg và Output formats
- [Wikipedia: Roofline model](https://en.wikipedia.org/wiki/Roofline_model) (25 phút) - Đọc Arithmetic intensity và Naive Roofline
- [DistServe - Abstract và Sec. 2 (TTFT, TPOT)](https://arxiv.org/abs/2401.09670) (20 phút) - Định nghĩa hai chỉ số độ trễ

**Thực hành**
- Khởi động (15 phút): Tra băng thông bộ nhớ của Apple M5 trên trang thông số của Apple (ghi link nguồn), rồi ước lượng trần tg tokens/s bằng băng thông chia cho kích thước file GGUF bạn sẽ dùng. Ghi con số trước khi đo.. DoD: Con số dự đoán và nguồn băng thông ghi trong vở trước khi chạy llama-bench..
- Cốt lõi (120 phút): Chọn một mô hình GGUF nhỏ, đặt trong 01_AI_Models/GGUF. Chạy llama-bench với -p 512 -n 128 -r 5 -o json cho 2 mức lượng tử hóa của cùng mô hình; tạo notebook bench_m5.ipynb đọc JSON và vẽ bảng.. DoD: Bảng pp và tg kèm độ lệch chuẩn, phiên bản llama.cpp, cấu hình máy, và đoạn so sánh với con số dự đoán ở phần Khởi động..
- Thử thách (60 phút): Viết ttft_itl.py bằng thư viện chuẩn (http.client) gửi 20 request streaming tới llama-server, đo TTFT và khoảng cách giữa các token, tính p50 và p95.. DoD: Script chạy được và bảng p50/p95 của TTFT và ITL..

**Tự kiểm tra**
1. (Giải thích) Vì sao decode thường bị giới hạn bởi băng thông bộ nhớ?
2. (Áp dụng) Một kernel có I nhỏ hơn hiệu năng đỉnh chia băng thông đỉnh. Hiệu năng tối đa của nó là gì?
3. (Dự đoán) Đổi mô hình từ Q8_0 sang Q4_K_M (file nhỏ gần một nửa). Dự đoán tg và pp đổi thế nào trước khi chạy llama-bench?
4. (Nhớ) TTFT đo pha nào, TPOT đo pha nào?

<details><summary>Đáp án</summary>

1. Mỗi bước decode đọc toàn bộ trọng số nhưng chỉ dùng chúng cho một token mỗi request, nên FLOPs trên byte rất thấp, nằm bên trái điểm ridge của roofline.
2. Băng thông đỉnh nhân I: kernel bị giới hạn bởi bộ nhớ.
3. tg dự kiến tăng đáng kể vì decode đọc ít byte hơn; pp tăng ít hoặc không tăng vì prefill nặng về tính toán và còn tốn thêm công giải lượng tử. Kiểm lại bằng số đo.
4. TTFT đo prefill (tới token đầu tiên), TPOT đo decode (thời gian mỗi token tiếp theo).

</details>

**Checkpoint:** [ ] bench_m5.ipynb có bảng pp/tg kèm độ lệch chuẩn và phiên bản phần mềm; [ ] Có một đoạn giải thích tg bằng băng thông bộ nhớ; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M3 - M3 - KV cache: kích thước, GQA và vòng decode có cache (ước lượng: 5 giờ)

**Vì sao học:** KV cache là thứ ăn bộ nhớ nhiều nhất khi phục vụ LLM và quyết định bao nhiêu request chạy cùng lúc được. Biết tính nó bằng tay là kỹ năng nền của mọi người làm inference.

**Đầu ra (làm được sau module):**
- [O1] Tính KV cache bằng công thức và khớp dưới 10% với số llama.cpp in ra khi nạp mô hình.
- [O3] Tự cài vòng decode có KV cache bằng NumPy, sinh ra đúng các token như vòng không cache.

**Kiến thức cốt lõi**
- **[Khóa học]** Key và value của token cũ không đổi nên được giữ lại; nhờ đó sinh n token chỉ còn O(n).
- **[Khóa học]** KV cache là chi phí bộ nhớ chính khi phục vụ LLM; GQA và MLA ra đời để giảm phần lưu cho mỗi token.
- **[Khóa học]** Bộ nhớ mỗi token bằng n_layers nhân n_kv_heads nhân (k_dim + v_dim) nhân số byte mỗi phần tử.
- **[Khóa học]** n_kv_head cho nhiều query head dùng chung một KV head; một KV head là multi-query attention.
- **[Khóa học]** MQA nhanh nhưng có thể giảm chất lượng; GQA với số KV head trung gian cho chất lượng gần multi-head và tốc độ gần MQA.

**Hiểu lầm và lỗi hay gặp:**
- "KV cache tỉ lệ với số tham số của mô hình." -> KV cache phụ thuộc số lớp, số KV head, head_dim, kiểu dữ liệu, số token và batch; kích thước FFN không ảnh hưởng.
- "GQA giảm số query head." -> GQA giữ nguyên số query head và giảm số key/value head; mỗi nhóm query head dùng chung một KV head.

**Tài liệu**
- modern/kv_cache.py (20 phút) - Đọc cả file, đặc biệt update và bytes_per_token
- modern/config.py - n_kv_head (10 phút) - Dòng 1-50 và kv_heads
- [GQA - Abstract và Sec. 2](https://arxiv.org/abs/2305.13245) (25 phút) - Hình so sánh MHA, GQA, MQA

**Thực hành**
- Khởi động (20 phút): Tính tay bytes mỗi token theo công thức cho cấu hình mặc định trong modern/config.py với n_kv_head để trống, bằng 4 và bằng 1, rồi mới gọi KVCache.bytes_per_token() để kiểm.. DoD: Ba con số tính tay khớp với bytes_per_token()..
- Cốt lõi (150 phút): Viết kv_decode.py bằng NumPy: một khối attention một lớp với trọng số ngẫu nhiên cố định seed, hai hàm generate_no_cache và generate_with_cache dùng greedy; viết test_kv_decode.py bằng pytest.. DoD: 64 token sinh ra trùng khớp giữa hai hàm; đồ thị thời gian theo n cho thấy bản có cache gần tuyến tính..
- Thử thách (60 phút): Nạp mô hình GGUF ở M2 bằng llama-cli hoặc llama-server với -c 4096 và -c 8192, đọc dòng log báo kích thước KV cache, so với công thức dùng thông số trong metadata GGUF.. DoD: Sai khác dưới 10% và một đoạn giải thích chênh lệch (kiểu dữ liệu của KV, làm tròn)..

**Tự kiểm tra**
1. (Áp dụng) Mô hình 32 lớp, 8 KV head, head_dim 128, KV kiểu fp16, ngữ cảnh 8192 token. KV cache của một request là bao nhiêu?
2. (Dự đoán) Đổi n_kv_head từ bằng n_head = 32 xuống 8. Dự đoán bytes_per_token() giảm bao nhiêu lần?
3. (Giải thích) Vì sao cache K và V mà không cache Q?
4. (Giải thích) Đánh đổi giữa MQA và GQA là gì?

<details><summary>Đáp án</summary>

1. 32 x 8 x (128 + 128) x 2 byte = 131072 byte = 128 KiB mỗi token; nhân 8192 token được 1 GiB.
2. Giảm 4 lần, vì bytes mỗi token tỉ lệ thuận với số KV head.
3. Ở bước mới chỉ query của token mới được dùng để attend vào mọi key cũ; query của token cũ không còn cần nữa.
4. MQA giảm KV cache nhiều nhất nhưng có thể giảm chất lượng; GQA giảm ít hơn nhưng chất lượng gần multi-head.

</details>

**Checkpoint:** [ ] test_kv_decode.py pass; [ ] Bảng KV cache tính tay khớp llama.cpp dưới 10%; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M4 - M4 - Lượng tử hóa: INT8, INT4, GPTQ, AWQ và GGUF (ước lượng: 5 giờ)

**Vì sao học:** Trên máy 32 GB, lượng tử hóa quyết định mô hình nào chạy được và chạy nhanh đến đâu. Chọn sai mức thì hoặc chậm, hoặc chất lượng tụt mà không biết.

**Đầu ra (làm được sau module):**
- [O4] Bảng so sánh ít nhất 3 mức lượng tử hóa của cùng một mô hình theo perplexity, tokens/s và bộ nhớ, kèm lựa chọn có lý do.
- [O3] Tự cài lượng tử hóa đối xứng INT8 và INT4 per-tensor và per-channel bằng NumPy và đo sai số.

**Kiến thức cốt lõi**
- **[Khóa học]** GPTQ lượng tử hóa trọng số một lần dựa trên thông tin bậc hai xấp xỉ, giảm số bit rất thấp mà độ chính xác giảm không đáng kể.
- **[Khóa học]** AWQ bảo vệ một phần nhỏ kênh trọng số nổi bật, chọn theo phân phối activation, bằng cách nhân scale thay vì dùng mixed precision.
- **[Khóa học]** Vì decode phải đọc toàn bộ trọng số mỗi bước, giảm số byte trọng số giúp decode nhanh hơn.

**Hiểu lầm và lỗi hay gặp:**
- "Bit càng thấp thì mọi thứ đều nhanh hơn." -> Decode nhanh hơn vì đọc ít byte; prefill nặng về tính toán và tốn thêm công giải lượng tử nên có thể không nhanh hơn. Phải đo cả pp và tg.
- "Trọng số quan trọng là trọng số có độ lớn lớn nhất." -> AWQ chọn kênh nổi bật theo phân phối activation chứ không theo trọng số.

**Tài liệu**
- [GPTQ - Abstract và Sec. 3](https://arxiv.org/abs/2210.17323) (30 phút) - Đọc ý tưởng, bỏ qua chứng minh
- [AWQ - Abstract và Sec. 3](https://arxiv.org/abs/2306.00978) (30 phút) - Phần quan sát về kênh nổi bật

**Thực hành**
- Khởi động (15 phút): Lượng tử hóa tay vector [0.1, -0.5, 2.0, 0.03] sang INT8 đối xứng: tính scale, giá trị nguyên và sai số từng phần tử, trước khi viết code.. DoD: Bảng tính tay trong vở và giải thích phần tử nào mất chính xác nhiều nhất..
- Cốt lõi (120 phút): Viết quant_lab.py bằng NumPy: lượng tử hóa đối xứng INT8 và INT4 theo per-tensor và per-channel cho một ma trận W có vài kênh outlier; đo MSE của X @ W so với bản float32; viết test_quant_lab.py.. DoD: pytest kiểm sai số mỗi phần tử không vượt quá nửa scale; bảng MSE bốn cấu hình và một đoạn giải thích tác động của outlier..
- Thử thách (90 phút): Dùng llama-quantize đưa cùng một mô hình về Q8_0, Q5_K_M và Q4_K_M; đo llama-perplexity trên cùng một file văn bản và llama-bench cho cả ba.. DoD: Bảng perplexity, pp, tg, dung lượng file cho ba mức và kết luận chọn mức nào cho máy 32 GB..

**Tự kiểm tra**
1. (Áp dụng) Lượng tử hóa đối xứng INT8 cho một tensor có max |x| = 2.0. Scale là bao nhiêu?
2. (Giải thích) Vì sao per-channel thường tốt hơn per-tensor khi có kênh outlier?
3. (Dự đoán) Chạy quant_lab.py với INT4 per-tensor trên W có một kênh outlier lớn. Dự đoán MSE so với INT4 per-channel trước khi chạy.
4. (Nhớ) AWQ dựa vào gì để chọn kênh cần bảo vệ?

<details><summary>Đáp án</summary>

1. scale = 2.0 / 127, giá trị nguyên là round(x / scale) trong khoảng [-127, 127].
2. Với per-tensor, outlier kéo scale lên cho cả tensor nên các kênh nhỏ mất gần hết độ phân giải; per-channel cho mỗi kênh scale riêng.
3. MSE của per-tensor dự kiến lớn hơn nhiều, vì scale bị outlier chi phối; kiểm bằng bảng kết quả.
4. Dựa vào phân phối activation, không dựa vào độ lớn trọng số.

</details>

**Checkpoint:** [ ] test_quant_lab.py pass; [ ] Bảng ba mức lượng tử hóa có perplexity, tốc độ và dung lượng; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M5 - M5 - Serving: batching, PagedAttention, prefix caching, chunked prefill (ước lượng: 6 giờ)

**Vì sao học:** Một mô hình phục vụ một người thì dễ; phục vụ nhiều người cùng lúc mà không lãng phí bộ nhớ là chỗ vLLM, SGLang và llama-server cạnh tranh. Đây là phần cốt lõi của nghề inference engineer.

**Đầu ra (làm được sau module):**
- [O3] Tự cài bộ cấp phát KV cache theo block kiểu PagedAttention và đo lãng phí so với cấp phát liền khối.
- [O4] Đo throughput và p95 ITL của llama-server theo số slot song song và chọn cấu hình theo một yêu cầu độ trễ.

**Kiến thức cốt lõi**
- **[Khóa học]** Throughput cao đòi hỏi gộp nhiều request vào một batch; decode hưởng lợi nhiều nhất từ batching.
- **[Khóa học]** KV cache mỗi request lớn và tăng giảm động; phân mảnh và nhân bản làm lãng phí bộ nhớ và giới hạn batch size.
- **[Khóa học]** PagedAttention quản lý KV cache theo trang như bộ nhớ ảo của hệ điều hành, cho lãng phí gần bằng không và chia sẻ KV cache trong và giữa các request.
- **[Khóa học]** RadixAttention của SGLang tái sử dụng KV cache giữa các lời gọi; máy trạng thái hữu hạn nén giúp giải mã output có cấu trúc nhanh hơn.
- **[Khóa học]** Chunked prefill chia prefill thành các khúc và chèn vào batch mà không dừng các decode đang chạy.

**Hiểu lầm và lỗi hay gặp:**
- "Tăng số request song song chỉ có lợi." -> Throughput tăng nhưng TTFT và ITL của từng người có thể tăng; chọn số slot theo yêu cầu độ trễ, không theo throughput tối đa.
- "Prefix caching chỉ có ích khi hai người hỏi cùng một câu." -> Cache ở mức KV của tiền tố: system prompt dùng chung và lịch sử hội thoại nhiều lượt đều được tái sử dụng.

**Tài liệu**
- [vLLM PagedAttention - Abstract, Sec. 3 và Sec. 4](https://arxiv.org/abs/2309.06180) (45 phút) - Hình block table và copy-on-write
- [Sarathi-Serve - Sec. 3 và Sec. 4](https://arxiv.org/abs/2403.02310) (30 phút) - Chunked prefill và stall-free batching
- [SGLang - Sec. RadixAttention](https://arxiv.org/abs/2312.07104) (25 phút) - Cây radix cho tiền tố dùng chung

**Thực hành**
- Khởi động (20 phút): Ước lượng tay số slot KV bị bỏ trống khi cấp phát liền khối 2048 token cho 8 request có độ dài thật lần lượt 100, 150, 220, 300, 350, 420, 500, 600, rồi làm lại với block 16 token.. DoD: Hai con số lãng phí và tỉ lệ lãng phí ghi trong vở..
- Cốt lõi (180 phút): Viết paged_kv.py: bộ cấp phát block (block_size 16), block table cho từng request, free list, và chia sẻ tiền tố bằng reference count; so sánh bộ nhớ dùng với cấp phát liền khối trên cùng tải; viết test_paged_kv.py.. DoD: pytest kiểm cấp phát, giải phóng và chia sẻ tiền tố đúng; bảng lãng phí hai cách cấp phát..
- Thử thách (90 phút): Chạy llama-server với --parallel 1, 4 và 8; dùng script tải đồng thời đo tokens/s tổng và p95 ITL; bật và tắt prefix cache với 8 request cùng system prompt dài để so TTFT.. DoD: Đồ thị throughput theo p95 ITL và bảng TTFT có và không có prefix cache..

**Tự kiểm tra**
1. (Giải thích) PagedAttention giải quyết vấn đề gì của KV cache?
2. (Áp dụng) Block 16 token, một request dài 100 token chiếm bao nhiêu block và bỏ trống bao nhiêu slot?
3. (Dự đoán) Gửi 8 request cùng một system prompt dài khi prefix cache bật. Dự đoán TTFT của các request sau request đầu thay đổi thế nào?
4. (Giải thích) Vì sao chunked prefill làm decode của request khác đỡ bị khựng?

<details><summary>Đáp án</summary>

1. Lãng phí do phân mảnh khi cấp phát liền khối theo độ dài tối đa, và nhân bản khi nhiều chuỗi dùng chung tiền tố; nhờ đó batch lớn hơn.
2. 7 block (112 slot), bỏ trống 12 slot ở block cuối.
3. Giảm, vì phần prefill của tiền tố chung đã có KV trong cache nên chỉ còn prefill phần riêng.
4. Một prefill dài không chiếm trọn một lượt; nó được chia khúc và ghép cùng các decode đang chạy nên các decode không phải chờ.

</details>

**Checkpoint:** [ ] test_paged_kv.py pass; [ ] Đồ thị throughput theo p95 ITL của llama-server; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M6 - M6 - Speculative decoding: sinh nhiều token mỗi lượt (ước lượng: 4 giờ)

**Vì sao học:** Khi decode bị giới hạn bởi băng thông, kiểm nhiều token trong một lượt tốn gần như kiểm một token. Speculative decoding khai thác đúng chỗ đó mà không đổi phân phối output.

**Đầu ra (làm được sau module):**
- [O3] Tự cài quy tắc chấp nhận và lấy mẫu lại của speculative sampling, kiểm bằng mô phỏng rằng phân phối output khớp mô hình đích.
- [O2] Đo tăng tốc thật của llama.cpp khi có draft model so với không có.

**Kiến thức cốt lõi**
- **[Khóa học]** Giải mã K token cần K lượt chạy nối tiếp; đây là giới hạn mà speculative decoding nhắm vào.
- **[Khóa học]** Speculative decoding chạy mô hình lớn song song trên output của mô hình nhỏ, có thể sinh nhiều token mỗi lượt mà không đổi phân phối output và không cần huấn luyện lại.
- **[Khóa học]** Mỗi bước decode phải đọc toàn bộ tham số, nên kiểm nhiều token một lượt tận dụng được cùng một lần đọc.
- **[Mở rộng]** Medusa thêm các decoding head phụ và attention dạng cây để kiểm nhiều ứng viên, không cần draft model riêng.

**Hiểu lầm và lỗi hay gặp:**
- "Speculative decoding đổi chất lượng lấy tốc độ." -> Quy tắc chấp nhận và lấy mẫu lại đảm bảo phân phối output đúng bằng mô hình đích; mô hình nhỏ chỉ đề xuất.
- "Draft model càng lớn càng tốt." -> Draft chậm thì mất lợi ích; cần draft rẻ và tỉ lệ chấp nhận đủ cao, phải đo cả hai.

**Tài liệu**
- [Speculative Decoding - Sec. 2 và Sec. 3](https://arxiv.org/abs/2211.17192) (40 phút) - Thuật toán speculative sampling và phân tích tăng tốc
- [Medusa - Abstract và Sec. 2](https://arxiv.org/abs/2401.10774) (20 phút) - Ý tưởng nhiều decoding head

**Thực hành**
- Khởi động (15 phút): Với p_target = [0.6, 0.4] và q_draft = [0.9, 0.1], tính tay xác suất chấp nhận khi draft đề xuất token 0 và phân phối lấy mẫu lại khi bị từ chối.. DoD: Hai kết quả tính tay trong vở trước khi code..
- Cốt lõi (120 phút): Viết spec_sampling.py bằng NumPy theo thuật toán trong paper; mô phỏng 100000 lần với vài cặp phân phối và so tần suất token với p_target; viết test_spec_sampling.py.. DoD: pytest kiểm tần suất lệch p_target dưới 0.01 cho mọi token..
- Thử thách (60 phút): Chạy llama-server với --model-draft (cặp mô hình cùng tokenizer) hoặc llama-speculative; đo tokens/s và tỉ lệ chấp nhận so với không có draft trên cùng prompt.. DoD: Bảng tokens/s và tỉ lệ chấp nhận có và không có draft, kèm giải thích..

**Tự kiểm tra**
1. (Áp dụng) Draft đề xuất token x với q(x) = 0.9, mô hình đích có p(x) = 0.6. Xác suất chấp nhận là bao nhiêu?
2. (Nhớ) Khi bị từ chối, lấy mẫu lại từ phân phối nào?
3. (Dự đoán) Nếu tỉ lệ chấp nhận gần bằng 0, dự đoán tốc độ so với không có draft?
4. (Giải thích) Vì sao speculative decoding giúp được khi decode bị giới hạn bởi bộ nhớ?

<details><summary>Đáp án</summary>

1. min(1, p(x)/q(x)) = 0.6 / 0.9 = 2/3.
2. Từ max(0, p - q) đã chuẩn hóa lại cho tổng bằng 1.
3. Chậm hơn, vì vẫn tốn thời gian chạy draft mà gần như mỗi lượt chỉ được một token.
4. Kiểm K token đề xuất trong một lượt chỉ đọc trọng số một lần, nên chi phí gần bằng một bước decode.

</details>

**Checkpoint:** [ ] test_spec_sampling.py pass; [ ] Bảng tăng tốc thật trên llama.cpp; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M7 - M7 - Kernel: FlashAttention, online softmax và Triton (ước lượng: 6 giờ)

**Vì sao học:** Ở tầng thấp nhất, tốc độ là chuyện di chuyển dữ liệu giữa các tầng bộ nhớ. FlashAttention là ví dụ kinh điển: cùng kết quả, ít truy cập bộ nhớ hơn.

**Đầu ra (làm được sau module):**
- [O3] Tự cài attention theo khối với online softmax bằng NumPy, khớp attention chuẩn với sai số dưới 1e-5.
- [O2] Viết một kernel Triton trên RTX 5060 Ti và đo băng thông đạt được so với đỉnh.

**Kiến thức cốt lõi**
- **[Khóa học]** Attention chuẩn tốn thời gian và bộ nhớ bậc hai theo độ dài; các phương pháp xấp xỉ thường không nhanh hơn về thời gian thực.
- **[Khóa học]** FlashAttention là attention chính xác, IO-aware, dùng tiling để giảm đọc ghi giữa HBM và SRAM trên chip.
- **[Khóa học]** Công thức attention trong code của khóa là điểm so khớp cho bản theo khối.
- **[Mở rộng]** Roofline cho biết kernel đang bị giới hạn bởi bộ nhớ hay tính toán, từ đó chọn hướng tối ưu.

**Hiểu lầm và lỗi hay gặp:**
- "FlashAttention là attention xấp xỉ." -> FlashAttention cho kết quả chính xác như attention chuẩn, chỉ đổi thứ tự tính và nơi lưu dữ liệu.
- "Muốn nhanh thì phải giảm FLOPs." -> Với kernel bị giới hạn bởi bộ nhớ, giảm số byte đọc ghi mới là chỗ thắng; FlashAttention còn tính lại một phần trong pass ngược mà vẫn nhanh hơn.

**Tài liệu**
- [FlashAttention - Sec. 3.1 (thuật toán)](https://arxiv.org/abs/2205.14135) (50 phút) - Algorithm 1, chép tay các biến m và l
- [Wikipedia: Roofline model - Naive Roofline](https://en.wikipedia.org/wiki/Roofline_model) (10 phút) - Ôn lại trước bài Triton

**Thực hành**
- Khởi động (20 phút): Làm online softmax trên giấy cho [1, 3, 2] chia làm hai khối [1, 3] và [2]: cập nhật max m và tổng l sau mỗi khối, so với softmax tính một lần.. DoD: Kết quả hai cách trùng nhau trong vở..
- Cốt lõi (180 phút): Viết flash_numpy.py: attention forward theo khối Br x Bc với causal mask và online softmax, đếm số lần đọc khối từ mảng lớn; viết test_flash_numpy.py so với attention chuẩn cho T từ 1 đến 513.. DoD: pytest pass với atol 1e-5; bảng số lần đọc theo kích thước khối..
- Thử thách (120 phút): Trên PC Windows có RTX 5060 Ti (có thể gửi việc qua OxideSwarm), làm theo tutorial fused softmax chính thức của Triton, đo GB/s so với torch.softmax theo độ dài hàng.. DoD: Bảng GB/s của hai bản và tỉ lệ so với băng thông đỉnh của card (ghi nguồn thông số)..

**Tự kiểm tra**
1. (Nhớ) Online softmax giữ những đại lượng nào khi đi qua từng khối?
2. (Giải thích) Vì sao attention chuẩn truy cập HBM nhiều?
3. (Dự đoán) Tăng kích thước khối Bc trong flash_numpy.py. Dự đoán kết quả số và số lần đọc thay đổi thế nào?
4. (Giải thích) Vì sao kernel fused softmax có cường độ tính toán cao hơn chuỗi kernel rời?

<details><summary>Đáp án</summary>

1. Giá trị lớn nhất m đến hiện tại và tổng l của exp(x - m), cùng đầu ra tích lũy được scale lại khi m thay đổi.
2. Nó ghi ma trận điểm T x T ra HBM rồi đọc lại để softmax và nhân V; FlashAttention giữ các khối trong SRAM nên không ghi ma trận đó.
3. Kết quả không đổi ngoài sai số làm tròn; số lần đọc khối giảm.
4. Nó đọc dữ liệu một lần và ghi kết quả một lần, thay vì ghi ra và đọc lại kết quả trung gian giữa các kernel.

</details>

**Checkpoint:** [ ] test_flash_numpy.py pass; [ ] Bảng băng thông kernel Triton (nếu dùng PC); [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M8 - M8 - Song song hóa và tách prefill/decode (ước lượng: 3 giờ)

**Vì sao học:** Mô hình lớn hơn một máy thì phải chia; cụm lớn thì phải chia cả hai pha. Ở mức này bạn cần hiểu đúng khái niệm và đo được trên hai máy mình có.

**Đầu ra (làm được sau module):**
- [O3] Mô phỏng tensor parallelism cho một khối MLP trên hai shard bằng NumPy, khớp kết quả với bản một máy.
- [O2] Đo tokens/s khi chia lớp của mô hình giữa Mac và PC qua mạng LAN và giải thích bằng băng thông.

**Kiến thức cốt lõi**
- **[Khóa học]** Tensor parallelism chia phép tính trong một lớp và chỉ cần chèn vài phép giao tiếp; nó bổ sung cho pipeline parallelism.
- **[Khóa học]** Đặt chung prefill và decode gây nhiễu lẫn nhau; tách chúng ra GPU khác nhau cho phép tối ưu riêng theo TTFT và TPOT.

**Hiểu lầm và lỗi hay gặp:**
- "Tensor parallel và pipeline parallel loại trừ nhau." -> Hai cách bổ sung cho nhau và thường dùng cùng lúc: tensor trong một node, pipeline giữa các node.
- "Tách prefill và decode chỉ để tăng throughput." -> Mục tiêu là đáp ứng cùng lúc yêu cầu TTFT và TPOT mà không phải cấp dư tài nguyên.

**Tài liệu**
- [Megatron-LM - Sec. 3 (MLP và attention song song)](https://arxiv.org/abs/1909.08053) (30 phút) - Hình chia cột rồi chia hàng
- [DistServe - Sec. 2 và Sec. 3](https://arxiv.org/abs/2401.09670) (30 phút) - Vì sao tách hai pha

**Thực hành**
- Khởi động (15 phút): Vẽ sơ đồ Mermaid chia W1 theo cột và W2 theo hàng của MLP cho hai thiết bị, đánh dấu chỗ cần all-reduce.. DoD: Sơ đồ trong notes.md chỉ đúng một chỗ all-reduce trong forward..
- Cốt lõi (75 phút): Viết tp_mlp.py: chia MLP hai lớp thành hai shard theo cách Megatron, cộng kết quả làm all-reduce; viết test_tp_mlp.py so với bản một máy.. DoD: pytest pass với atol 1e-6..
- Thử thách (60 phút): Dùng backend RPC của llama.cpp chia lớp mô hình giữa Mac và PC trong LAN; đo tokens/s so với một máy và ước lượng lưu lượng mạng mỗi token.. DoD: Bảng một máy và hai máy kèm giải thích bằng băng thông mạng..

**Tự kiểm tra**
1. (Giải thích) Trong MLP kiểu Megatron, vì sao chia W1 theo cột và W2 theo hàng?
2. (Dự đoán) Chạy test_tp_mlp.py nhưng chia W1 theo hàng. Dự đoán điều gì xảy ra?
3. (Giải thích) Vì sao chia mô hình qua LAN thường làm decode chậm hơn một máy nếu mô hình vừa một máy?
4. (Nhớ) DistServe tối ưu theo hai chỉ số nào?

<details><summary>Đáp án</summary>

1. Để mỗi shard áp hàm kích hoạt độc lập trên phần của mình và chỉ cần một lần all-reduce sau W2.
2. Kết quả sai vì hàm kích hoạt phi tuyến bị áp lên tổng riêng phần, trừ khi thêm all-reduce trước hàm kích hoạt.
3. Mỗi token phải truyền activation qua mạng có độ trễ và băng thông kém xa bộ nhớ trong máy.
4. TTFT cho prefill và TPOT cho decode.

</details>

**Checkpoint:** [ ] test_tp_mlp.py pass; [ ] Bảng đo một máy và hai máy; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

### Module M9 - M9 - AI gateway, quan sát và chi phí trên mỗi token (ước lượng: 5 giờ)

**Vì sao học:** Doanh nghiệp không mua tokens/s, họ mua độ trễ ổn định và hóa đơn thấp. Gateway là nơi định tuyến, chịu lỗi, giới hạn tải và đo đạc; chi phí trên mỗi token là con số nói chuyện với người trả tiền.

**Đầu ra (làm được sau module):**
- [O5] Gateway bằng asyncio thư viện chuẩn đứng trước llama-server với routing, fallback qua circuit breaker, token bucket, cache khớp chính xác và đo TTFT/ITL p50/p95.
- [O6] Phép tính chi phí trên một triệu token từ số đo của chính hệ thống.

**Kiến thức cốt lõi**
- **[Mở rộng]** Token bucket giới hạn tốc độ trung bình bằng tốc độ thêm token và độ bùng nổ bằng độ sâu của xô.
- **[Mở rộng]** Circuit breaker đếm lỗi và ngắt khi vượt ngưỡng, để lời gọi sau trả lỗi ngay hoặc chuyển sang backend dự phòng.
- **[Khóa học]** TTFT và TPOT là hai chỉ số độ trễ cần theo dõi riêng; throughput cao cần batch đủ lớn, nên gateway phải cân giữa hai mục tiêu.

**Hiểu lầm và lỗi hay gặp:**
- "Độ trễ trung bình là đủ để theo dõi dịch vụ." -> Theo dõi p95 và p99; người dùng cảm nhận những request chậm nhất.
- "Semantic cache an toàn cho mọi câu hỏi giống nhau về nghĩa." -> Hai câu gần nghĩa có thể cần câu trả lời khác; bắt đầu bằng cache khớp chính xác, đặt ngưỡng chặt, không cache câu có dữ liệu cá nhân.

**Tài liệu**
- [Wikipedia: Token bucket](https://en.wikipedia.org/wiki/Token_bucket) (15 phút) - Phần Overview và Algorithm
- [Martin Fowler: CircuitBreaker](https://martinfowler.com/bliki/CircuitBreaker.html) (15 phút) - Ý tưởng và ví dụ
- [DistServe - Abstract (SLO theo TTFT và TPOT)](https://arxiv.org/abs/2401.09670) (10 phút) - Ôn lại khái niệm goodput

**Thực hành**
- Khởi động (20 phút): Với giá thuê GPU giả định theo giờ và tokens/s đo ở M5, viết công thức và tính chi phí cho một triệu token; làm lại cho máy Mac với giá điện và công suất ước lượng (ghi rõ giả định).. DoD: Hai phép tính có đơn vị đầy đủ và danh sách giả định..
- Cốt lõi (180 phút): Viết gateway.py bằng asyncio thư viện chuẩn: hai backend llama-server, routing theo model, circuit breaker và fallback, token bucket theo client, cache khớp chính xác, ghi TTFT và ITL; viết test_gateway.py có test chaos tắt backend chính giữa lúc chạy tải.. DoD: Test chaos pass (mọi request trả lời qua fallback); gateway in p50/p95 của TTFT và ITL..
- Thử thách (60 phút): Thêm semantic cache dùng embedding từ llama-server với ngưỡng cosine; đo tỉ lệ trúng cache và số câu trả lời sai trên một bộ câu hỏi tự soạn.. DoD: Bảng tỉ lệ trúng và tỉ lệ sai theo ba ngưỡng, kèm lựa chọn ngưỡng..

**Tự kiểm tra**
1. (Áp dụng) Token bucket có tốc độ 10 token/giây và độ sâu 20. Một client im lặng lâu rồi gửi dồn 30 request cùng lúc. Bao nhiêu request qua ngay?
2. (Giải thích) Khi circuit breaker đang ngắt, gateway nên làm gì với request mới?
3. (Dự đoán) Chạy test chaos nhưng quên đặt timeout cho lời gọi backend. Dự đoán điều gì xảy ra với p95 TTFT?
4. (Giải thích) Vì sao phải báo p95 chứ không chỉ trung bình?

<details><summary>Đáp án</summary>

1. 20 request qua ngay vì xô đầy 20 token; 10 request còn lại phải chờ hoặc bị từ chối.
2. Không gọi backend lỗi nữa; chuyển sang backend dự phòng hoặc trả lỗi nhanh, rồi định kỳ thử lại để đóng mạch khi backend hồi phục.
3. p95 TTFT tăng vọt vì request treo chờ backend chết cho tới timeout mặc định trước khi breaker kịp đếm lỗi.
4. Trung bình che các request chậm; p95 cho biết 5% người dùng chậm nhất đang chịu bao lâu.

</details>

**Checkpoint:** [ ] test_gateway.py pass gồm test chaos; [ ] Bảng p50/p95 TTFT và ITL; [ ] Phép tính chi phí trên một triệu token; [ ] Đạt ít nhất 3/4 câu tự kiểm tra

## 5. Ôn tập giãn cách và ôn xen kẽ

Mỗi lượt 5-10 phút: trả lời lại 2-3 câu tự kiểm tra (ưu tiên câu từng sai), đọc lại Sổ lỗi của module; đúng cả lượt D+7 và D+21 thì coi là vững. Ngày ôn không phải ngày học thì làm đầu buổi gần nhất; học trễ thì tính lại từ ngày xong thật.

| Module | Học xong | D+1 | D+3 | D+7 | D+21 |
|---|---|---|---|---|---|
| M1 | 2027-01-02 | 01-03 | 01-05 | 01-09 | 01-23 |
| M2 | 2027-01-20 | 01-21 | 01-23 | 01-27 | 02-10 |
| M3 | 2027-02-06 | 02-07 | 02-09 | 02-13 | 02-27 |
| M4 | 2027-02-27 | 02-28 | 03-02 | 03-06 | 03-20 |
| M5 | 2027-03-24 | 03-25 | 03-27 | 03-31 | 04-14 |
| M6 | 2027-04-10 | 04-11 | 04-13 | 04-17 | 05-01 |
| M7 | 2027-05-01 | 05-02 | 05-04 | 05-08 | 05-22 |
| M8 | 2027-05-15 | 05-16 | 05-18 | 05-22 | 06-05 |
| M9 | 2027-06-05 | 06-06 | 06-08 | 06-12 | 06-26 |

**Ôn xen kẽ** (30 phút, trộn module):
- **Ôn xen kẽ 1 (M1) (2027-01-13):** Ôn tập, trả lời lại câu hỏi tự kiểm tra và kiểm tra Sổ lỗi cho các module hoàn thành trước đó.
- **Ôn xen kẽ 2 (M1, M2, M3) (2027-02-10):** Ôn tập, trả lời lại câu hỏi tự kiểm tra và kiểm tra Sổ lỗi cho các module hoàn thành trước đó.
- **Ôn xen kẽ 3 (M1, M2, M3, M4) (2027-03-10):** Ôn tập, trả lời lại câu hỏi tự kiểm tra và kiểm tra Sổ lỗi cho các module hoàn thành trước đó.
- **Ôn xen kẽ 4 (M1, M2, M3, M4, M5) (2027-04-07):** Ôn tập, trả lời lại câu hỏi tự kiểm tra và kiểm tra Sổ lỗi cho các module hoàn thành trước đó.
- **Ôn xen kẽ 5 (M1, M2, M3, M4, M5, M6, M7) (2027-05-05):** Ôn tập, trả lời lại câu hỏi tự kiểm tra và kiểm tra Sổ lỗi cho các module hoàn thành trước đó.
- **Ôn xen kẽ 6 (M1, M2, M3, M4, M5, M6, M7, M8) (2027-06-02):** Ôn tập, trả lời lại câu hỏi tự kiểm tra và kiểm tra Sổ lỗi cho các module hoàn thành trước đó.

## 6. Dự án tổng hợp

**Báo cáo benchmark inference trên Apple M5 và RTX 5060 Ti:** Gom số đo của M2, M4, M5, M6 và M9 thành một repo công khai: phương pháp đo, lệnh tái lập, bảng kết quả, đồ thị, chi phí trên một triệu token, và một bài viết kỹ thuật kể lại các tối ưu đã thử và cái nào không hiệu quả.
- **DoD:** README công khai có phương pháp đo, lệnh tái lập, bảng kết quả và phép tính chi phí trên một triệu token; một người khác chạy lại được ít nhất một bảng.
- **Phạm vi:** 10_Inference_Systems; 01_AI_Models/GGUF; teamwork_projects/OxideSwarm (tùy chọn)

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

| File cũ | Dùng được? | Dùng cho việc gì |
|---|---|---|
| [09_LLM_From_Scratch/00_Reference_Original/src/models/modern/kv_cache.py](09_LLM_From_Scratch/00_Reference_Original/src/models/modern/kv_cache.py) | KV cache tham chiếu bằng PyTorch | Đối chiếu với kv_decode.py ở M3 |
| [07_Model_Deployment_API/server.py](07_Model_Deployment_API/server.py) | API phục vụ mô hình scikit-learn | Ví dụ đơn giản về serving trước khi lên LLM |

## 9. Theo dõi tiến độ

- [ ] M1 Prefill và decode: Stage 02 pass và đồ thị không cache
- [ ] M2 Roofline và benchmark: bench_m5.ipynb
- [ ] M3 KV cache: test_kv_decode.py pass
- [ ] M4 Lượng tử hóa: bảng ba mức
- [ ] M5 Serving: test_paged_kv.py pass và đồ thị llama-server
- [ ] M6 Speculative decoding: test_spec_sampling.py pass
- [ ] M7 Kernel: test_flash_numpy.py pass
- [ ] M8 Song song hóa: test_tp_mlp.py pass
- [ ] M9 Gateway: test_gateway.py pass
- [ ] Capstone: báo cáo benchmark công khai

## 10. Nguồn tham khảo

| Tên | URL / Đường dẫn | Nhãn | Chất lượng |
|---|---|---|---|
| [modern/kv_cache.py - KV cache tham chiếu (LLM From Scratch)](/Volumes/KINGSTON/02_Learning_Knowledge/Machine_Learning/09_LLM_From_Scratch/00_Reference_Original/src/models/modern/kv_cache.py) | /Volumes/KINGSTON/02_Learning_Knowledge/Machine_Learning/09_LLM_From_Scratch/00_Reference_Original/src/models/modern/kv_cache.py | **[Khóa học]** | 5/5 (Code trong khóa ML của người học, có docstring giải thích chi phí KV cache và hàm bytes_per_token.) |
| [modern/config.py - cấu hình GQA/MLA (LLM From Scratch)](/Volumes/KINGSTON/02_Learning_Knowledge/Machine_Learning/09_LLM_From_Scratch/00_Reference_Original/src/models/modern/config.py) | /Volumes/KINGSTON/02_Learning_Knowledge/Machine_Learning/09_LLM_From_Scratch/00_Reference_Original/src/models/modern/config.py | **[Khóa học]** | 5/5 (Code trong khóa ML, định nghĩa n_kv_head cho grouped-query attention.) |
| [src/models/attention.py - causal self-attention (LLM From Scratch)](/Volumes/KINGSTON/02_Learning_Knowledge/Machine_Learning/09_LLM_From_Scratch/00_Reference_Original/src/models/attention.py) | /Volumes/KINGSTON/02_Learning_Knowledge/Machine_Learning/09_LLM_From_Scratch/00_Reference_Original/src/models/attention.py | **[Khóa học]** | 5/5 (Code attention mà người học dùng ở Stage 02, nền cho phần prefill/decode.) |
| [Efficient Memory Management for Large Language Model Serving with PagedAttention (vLLM)](https://arxiv.org/abs/2309.06180) | https://arxiv.org/abs/2309.06180 | **[Khóa học]** | 5/5 (Paper gốc của vLLM, SOSP 2023; nguồn chuẩn về KV cache, phân mảnh bộ nhớ và batching.) |
| [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135) | https://arxiv.org/abs/2205.14135 | **[Khóa học]** | 5/5 (Paper gốc về attention theo khối, online softmax và phân tích IO.) |
| [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192) | https://arxiv.org/abs/2211.17192 | **[Khóa học]** | 5/5 (Paper gốc của speculative decoding, ICML 2023, có chứng minh giữ nguyên phân phối output.) |
| [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers](https://arxiv.org/abs/2210.17323) | https://arxiv.org/abs/2210.17323 | **[Khóa học]** | 5/5 (Paper gốc của GPTQ, ICLR 2023.) |
| [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://arxiv.org/abs/2306.00978) | https://arxiv.org/abs/2306.00978 | **[Khóa học]** | 5/5 (Paper gốc của AWQ, MLSys 2024.) |
| [SGLang: Efficient Execution of Structured Language Model Programs (RadixAttention)](https://arxiv.org/abs/2312.07104) | https://arxiv.org/abs/2312.07104 | **[Khóa học]** | 5/5 (Paper gốc của SGLang và RadixAttention cho prefix caching.) |
| [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](https://arxiv.org/abs/2403.02310) | https://arxiv.org/abs/2403.02310 | **[Khóa học]** | 5/5 (Paper gốc về chunked prefill và stall-free batching, OSDI 2024.) |
| [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized LLM Serving](https://arxiv.org/abs/2401.09670) | https://arxiv.org/abs/2401.09670 | **[Khóa học]** | 5/5 (Paper gốc về tách cụm prefill/decode, OSDI 2024.) |
| [Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/abs/1909.08053) | https://arxiv.org/abs/1909.08053 | **[Khóa học]** | 5/5 (Paper gốc về tensor parallelism trong lớp MLP và attention.) |
| [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245) | https://arxiv.org/abs/2305.13245 | **[Khóa học]** | 5/5 (Paper gốc về grouped-query attention, giảm kích thước KV cache.) |
| [Wikipedia: Roofline model](https://en.wikipedia.org/wiki/Roofline_model) | https://en.wikipedia.org/wiki/Roofline_model | **[Mở rộng]** | 4/5 (Tóm tắt chuẩn về mô hình roofline, dẫn về paper Williams et al. 2009.) |
| [llama.cpp - llama-bench README](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md) | https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md | **[Khóa học]** | 4/5 (Tài liệu chính thức của công cụ benchmark đã cài trên máy người học.) |
| [Medusa: Simple LLM Inference Acceleration Framework with Multiple Decoding Heads](https://arxiv.org/abs/2401.10774) | https://arxiv.org/abs/2401.10774 | **[Mở rộng]** | 4/5 (Biến thể speculative decoding không cần draft model riêng.) |
| [Wikipedia: Token bucket](https://en.wikipedia.org/wiki/Token_bucket) | https://en.wikipedia.org/wiki/Token_bucket | **[Mở rộng]** | 4/5 (Thuật toán rate limiting chuẩn dùng trong gateway.) |
| [Martin Fowler: CircuitBreaker](https://martinfowler.com/bliki/CircuitBreaker.html) | https://martinfowler.com/bliki/CircuitBreaker.html | **[Mở rộng]** | 4/5 (Mô tả kinh điển về mẫu circuit breaker cho fallback khi backend lỗi.) |
