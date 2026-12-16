# Tasks

## Polaris
- [ ] [Deadline: 2027-01-02 23:59] [Priority: P2] Học bài 1: M1 - Transformer nhìn từ phía inference: prefill và decode
- [ ] [Deadline: 2027-01-20 23:59] [Priority: P2] Học bài 2: M2 - Đo trước, tối ưu sau: roofline và benchmark trên Apple M5
- [ ] [Deadline: 2027-02-06 23:59] [Priority: P2] Học bài 3: M3 - KV cache: kích thước, GQA và vòng decode có cache
- [ ] [Deadline: 2027-02-27 23:59] [Priority: P2] Học bài 4: M4 - Lượng tử hóa: INT8, INT4, GPTQ, AWQ và GGUF
- [ ] [Deadline: 2027-03-24 23:59] [Priority: P2] Học bài 5: M5 - Serving: batching, PagedAttention, prefix caching, chunked prefill
- [ ] [Deadline: 2027-04-10 23:59] [Priority: P2] Học bài 6: M6 - Speculative decoding: sinh nhiều token mỗi lượt
- [ ] [Deadline: 2027-05-01 23:59] [Priority: P2] Học bài 7: M7 - Kernel: FlashAttention, online softmax và Triton
- [ ] [Deadline: 2027-05-15 23:59] [Priority: P2] Học bài 8: M8 - Song song hóa và tách prefill/decode
- [ ] [Deadline: 2027-06-05 23:59] [Priority: P2] Học bài 9: M9 - AI gateway, quan sát và chi phí trên mỗi token
- [ ] [Deadline: 2027-01-02 23:59] [Priority: P2] Checkpoint Module M1: test_attention.py của Stage 02 pass; Đồ thị thời gian sinh không cache theo n và 3 câu giải thích; Đạt ít nhất 3/4 câu tự kiểm tra không mở tài liệu
- [ ] [Deadline: 2027-01-20 23:59] [Priority: P2] Checkpoint Module M2: bench_m5.ipynb có bảng pp/tg kèm độ lệch chuẩn và phiên bản phần mềm; Có một đoạn giải thích tg bằng băng thông bộ nhớ; Đạt ít nhất 3/4 câu tự kiểm tra
- [ ] [Deadline: 2027-02-06 23:59] [Priority: P2] Checkpoint Module M3: test_kv_decode.py pass; Bảng KV cache tính tay khớp llama.cpp dưới 10%; Đạt ít nhất 3/4 câu tự kiểm tra
- [ ] [Deadline: 2027-02-27 23:59] [Priority: P2] Checkpoint Module M4: test_quant_lab.py pass; Bảng ba mức lượng tử hóa có perplexity, tốc độ và dung lượng; Đạt ít nhất 3/4 câu tự kiểm tra
- [ ] [Deadline: 2027-03-24 23:59] [Priority: P2] Checkpoint Module M5: test_paged_kv.py pass; Đồ thị throughput theo p95 ITL của llama-server; Đạt ít nhất 3/4 câu tự kiểm tra
- [ ] [Deadline: 2027-04-10 23:59] [Priority: P2] Checkpoint Module M6: test_spec_sampling.py pass; Bảng tăng tốc thật trên llama.cpp; Đạt ít nhất 3/4 câu tự kiểm tra
- [ ] [Deadline: 2027-05-01 23:59] [Priority: P2] Checkpoint Module M7: test_flash_numpy.py pass; Bảng băng thông kernel Triton (nếu dùng PC); Đạt ít nhất 3/4 câu tự kiểm tra
- [ ] [Deadline: 2027-05-15 23:59] [Priority: P2] Checkpoint Module M8: test_tp_mlp.py pass; Bảng đo một máy và hai máy; Đạt ít nhất 3/4 câu tự kiểm tra
- [ ] [Deadline: 2027-06-05 23:59] [Priority: P2] Checkpoint Module M9: test_gateway.py pass gồm test chaos; Bảng p50/p95 TTFT và ITL; Phép tính chi phí trên một triệu token; Đạt ít nhất 3/4 câu tự kiểm tra
