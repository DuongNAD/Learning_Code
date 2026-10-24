---
layout: cover
background: '#0b0f19'
class: text-center
---

# GCI World 2026 — Buổi 1
<div class="text-xl text-indigo-400 font-semibold mb-4">Định Hướng & Tư Duy Định Lượng (Orientation & Data-Driven Mindset)</div>
<div class="text-sm text-gray-400">7-Eleven Tanpin Kanri • Data Flywheel • Dark Data • Phân Tích Thực Chiến</div>

<div class="mt-8 flex justify-center gap-4">
  <span class="badge-indigo">Syllabus 14 Tuần</span>
  <span class="badge-cyan">Omnicampus</span>
  <span class="badge-amber">Food Truck Simulator</span>
  <span class="badge-emerald">Matsuo Lab UTokyo</span>
</div>

<!-- Note: Buổi 1 Orientation - Introducing data-driven thinking, the 7-Eleven Tanpin Kanri case study, and the AI moat data flywheel. -->

---
layout: default
background: '#0b0f19'
---

# Buổi 1: Tư Duy Kinh Doanh Dẫn Dắt Bởi Dữ Liệu
<div class="text-gray-400 mb-3">Từ trực giác cảm tính sang chu trình giả thuyết - kiểm chứng liên tục</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-4">
    <div class="text-base font-bold text-indigo-400 mb-2 flex items-center gap-2">
      <span>7-Eleven Tanpin Kanri (Quản Lý Từng Đơn Vị Sản Phẩm)</span>
    </div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Không phỏng đoán doanh số. Mỗi nhân viên cửa hàng lập giả thuyết theo thời tiết, sự kiện địa phương và kiểm chứng qua dữ liệu bán hàng POS thời gian thực.
    </p>
    <div class="p-2.5 bg-black/40 rounded-lg text-xs font-mono text-cyan-300">
      Giả thuyết &rarr; Đặt hàng &rarr; Bán lẻ &rarr; Đối soát POS &rarr; Tối ưu tồn kho
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-base font-bold text-cyan-400 mb-2 flex items-center gap-2">
      <span>Data Flywheel & AI Moat</span>
    </div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Bánh đà dữ liệu tạo ra hào kinh tế tự vệ (Economic Moat): Người dùng tăng &rarr; Dữ liệu nhiều &rarr; Mô hình tối ưu &rarr; Trải nghiệm vượt trội.
    </p>
    <div class="p-2.5 bg-black/40 rounded-lg text-xs font-mono text-emerald-300">
      More Users &rarr; More Data &rarr; Better AI &rarr; Better Product
    </div>
  </div>
</div>

<div class="mt-3 p-2.5 bg-slate-900/60 rounded-lg border border-slate-800 text-xs text-slate-300">
  <b>Triết lý đào tạo Matsuo Lab:</b> Chuyển hóa người học từ người tiếp thu AI thụ động thành Nhà Giải Quyết Vấn Đề Dựa Trên Dữ Liệu (Data-Driven Problem Solver). Kho dữ liệu tĩnh không còn là hào lũy trước Foundation Models; lợi thế phòng thủ độc quyền nằm ở tích hợp quy trình tác nghiệp (Workflow Integration).
</div>

<!-- Note: 7-Eleven Tanpin Kanri minh họa cho chu trình thực nghiệm khoa học, trong khi Data Flywheel tạo ra hào lũy phòng thủ. -->

---
layout: default
background: '#0b0f19'
---

# Buổi 1: Hiện Tượng "Dark Data" & Chi Phí Cơ Hội
<div class="text-gray-400 mb-2">Dữ liệu không bao giờ được ghi nhận: Khách hàng bỏ đi khi hết hàng</div>

<div class="flex items-center justify-between gap-4 px-3 py-1.5 bg-amber-500/10 border border-amber-500/30 rounded-lg text-xs mb-2">
  <div class="flex items-center gap-2">
    <span class="badge-amber font-mono font-bold text-[10px] shrink-0">Bẫy Dark Data</span>
    <span class="text-gray-300 text-xs">POS chỉ ghi nhận đơn hàng thành công; nhu cầu bị bỏ lỡ khi đứt hàng là dữ liệu vô hình:</span>
  </div>
  <div class="text-xs font-mono text-amber-300 shrink-0">
    $$\text{Thất Thoát} = \Delta \text{Khách} \times (\text{Giá Bán} - \text{Giá Vốn})$$
  </div>
</div>

<FoodTruckSimulator :unitPrice="5" :unitCost="2.5" />

<!-- Note: Dữ liệu quan sát được (Observed) bị cắt cụt do hết hàng, dữ liệu tối (Dark Data) là cơ hội kinh doanh bị bỏ lỡ. -->

---
layout: default
background: '#0b0f19'
---

# Sân Khấu Tương Tác: Bánh Đà Dữ Liệu & Hào Lũy AI
<div class="text-gray-400 mb-2 text-xs">Nhúng sâu vào quy trình tác nghiệp tạo ra vòng xoay dữ liệu tự cường hóa độc quyền</div>

<div class="mb-2 px-3 py-1.5 bg-indigo-950/40 border border-indigo-500/30 rounded-lg text-xs text-indigo-200 flex items-center justify-between">
  <div>
    <b>Luận điểm chiến lược:</b> <i>"There is no moat in having databases"</i> — Lợi thế độc quyền hình thành từ dữ liệu phản hồi nhúng sâu vào tác nghiệp người dùng.
  </div>
  <span class="badge-indigo text-[10px] shrink-0 font-mono ml-2">Matsuo AI Moat</span>
</div>

<DataFlywheel />

<!-- Note: Tương tác người dùng sản sinh dữ liệu phản hồi độc quyền, huấn luyện mô hình vượt trội và giữ chân người dùng. -->

---
layout: default
background: '#0b0f19'
---

# Khoa Học Dữ Liệu Như Một Khoa Học Thực Nghiệm
<div class="text-gray-400 mb-2.5 text-xs">Case Study 7-Eleven Japan: Chu trình thực nghiệm giả thuyết khép kín theo thời gian thực</div>

<div class="grid grid-cols-4 gap-3 mb-2.5">
  <div class="card-glass p-3 text-center border-t-2 border-indigo-400">
    <div class="w-7 h-7 rounded-full bg-indigo-500/20 text-indigo-400 font-bold flex items-center justify-center mx-auto mb-1.5 text-xs">1</div>
    <div class="font-bold text-indigo-300 text-xs mb-1">Thu Thập Dữ Liệu</div>
    <p class="text-[11px] text-gray-400 leading-snug">Nhiệt độ theo giờ, dự báo thời tiết, lịch sự kiện học sinh & công sở địa phương.</p>
  </div>
  <div class="card-glass p-3 text-center border-t-2 border-cyan-400">
    <div class="w-7 h-7 rounded-full bg-cyan-500/20 text-cyan-400 font-bold flex items-center justify-center mx-auto mb-1.5 text-xs">2</div>
    <div class="font-bold text-cyan-300 text-xs mb-1">Lập Giả Thuyết</div>
    <p class="text-[11px] text-gray-400 leading-snug">Thiết lập giả định định lượng trước 10:00 sáng (ví dụ: ngày nóng tăng 50% đồ uống mát).</p>
  </div>
  <div class="card-glass p-3 text-center border-t-2 border-emerald-400">
    <div class="w-7 h-7 rounded-full bg-emerald-500/20 text-emerald-400 font-bold flex items-center justify-center mx-auto mb-1.5 text-xs">3</div>
    <div class="font-bold text-emerald-300 text-xs mb-1">Hành Động Can Thiệp</div>
    <p class="text-[11px] text-gray-400 leading-snug">Đặt hàng số lượng chính xác, sắp xếp mặt tiền quầy kệ đón đầu luồng khách.</p>
  </div>
  <div class="card-glass p-3 text-center border-t-2 border-amber-400">
    <div class="w-7 h-7 rounded-full bg-amber-500/20 text-amber-400 font-bold flex items-center justify-center mx-auto mb-1.5 text-xs">4</div>
    <div class="font-bold text-amber-300 text-xs mb-1">Đối Soát & Hiệu Chỉnh</div>
    <p class="text-[11px] text-gray-400 leading-snug">Đối chiếu dữ liệu POS lúc 21:00 tối, tính sai số và cập nhật giả thuyết sáng mai.</p>
  </div>
</div>

<div class="p-2.5 bg-slate-900/60 rounded-xl border border-slate-800 text-xs text-slate-300">
  <span class="text-emerald-400 font-bold">Khắc cốt ghi tâm:</span> Dữ liệu chỉ có giá trị khi dẫn tới một hành động can thiệp thực tế (Actionable Intervention). Thu thập hàng Terabyte dữ liệu mà không thay đổi cách ra quyết định thì chỉ gây lãng phí chi phí lưu trữ!
</div>

<!-- Note: Chu trình thực nghiệm bán lẻ Tanpin Kanri biến mỗi nhân viên thành một nhà khoa học dữ liệu thực thụ. -->

---
layout: default
background: '#0b0f19'
---

# Nấc Thang 5 Bước Machine Learning (ML Ladder)
<div class="text-gray-400 mb-2.5 text-xs">Chiến lược phân tầng tối ưu hóa mô hình thực chiến trên bảng xếp hạng Omnicampus</div>

<div class="grid grid-cols-3 gap-3 mb-2.5">
  <div class="card-glass p-3 border-t-2 border-gray-500">
    <div class="flex items-center justify-between mb-1">
      <span class="text-xs font-bold text-gray-300">Bước 1</span>
      <span class="badge-indigo text-[10px] font-mono">Baseline</span>
    </div>
    <div class="text-xs font-semibold text-cyan-400 mb-1">Submit Baseline</div>
    <p class="text-xs text-gray-400 leading-snug">Chạy notebook mẫu, nộp kết quả đầu tiên để có điểm đối chứng và kiểm tra pipeline.</p>
  </div>
  <div class="card-glass p-3 border-t-2 border-indigo-500">
    <div class="flex items-center justify-between mb-1">
      <span class="text-xs font-bold text-indigo-300">Bước 2</span>
      <span class="badge-indigo text-[10px] font-mono">Features</span>
    </div>
    <div class="text-xs font-semibold text-indigo-400 mb-1">Thêm Feature Cơ Bản</div>
    <p class="text-xs text-gray-400 leading-snug">Khai thác các trường dữ liệu còn sót trong CSV/Excel mà baseline chưa đưa vào.</p>
  </div>
  <div class="card-glass p-3 border-t-2 border-cyan-500">
    <div class="flex items-center justify-between mb-1">
      <span class="text-xs font-bold text-cyan-300">Bước 3</span>
      <span class="badge-cyan text-[10px] font-mono">GBDT</span>
    </div>
    <div class="text-xs font-semibold text-cyan-400 mb-1">Đổi Thuật Toán GBDT</div>
    <p class="text-xs text-gray-400 leading-snug">Chuyển sang các cây tăng cường gradient mạnh mẽ: LightGBM, XGBoost, CatBoost.</p>
  </div>
</div>

<div class="grid grid-cols-2 gap-3 mb-2.5">
  <div class="card-glass p-3 border-t-2 border-amber-500">
    <div class="flex items-center justify-between mb-1">
      <span class="text-xs font-bold text-amber-300">Bước 4</span>
      <span class="badge-amber text-[10px] font-mono">Tuning</span>
    </div>
    <div class="text-xs font-semibold text-amber-400 mb-1">Tối Ưu Siêu Tham Số</div>
    <p class="text-xs text-gray-400 leading-snug">Ứng dụng Optuna tìm kiếm Bayesian (TPE Sampler) để tìm bộ siêu tham số tối ưu.</p>
  </div>
  <div class="card-glass p-3 border-t-2 border-emerald-500">
    <div class="flex items-center justify-between mb-1">
      <span class="text-xs font-bold text-emerald-300">Bước 5</span>
      <span class="badge-emerald text-[10px] font-mono">Ensemble</span>
    </div>
    <div class="text-xs font-semibold text-emerald-400 mb-1">Feature Chéo & Ensemble</div>
    <p class="text-xs text-gray-400 leading-snug">Tạo đặc trưng tương tác chéo và kết hợp nhiều mô hình (Blending/Stacking) để triệt tiêu phương sai.</p>
  </div>
</div>

<div class="p-2.5 bg-amber-950/40 border border-amber-500/30 rounded-lg text-xs text-amber-200">
  <b>Nguyên tắc vàng:</b> Luôn hoàn thành Bước 1 (Baseline) trước khi tinh chỉnh. Tuyệt đối không nhảy cóc lên Bước 5 khi chưa hiểu rõ phân phối dữ liệu ở Bước 2!
</div>

<!-- Note: Luôn có kết quả kiểm thử chuẩn Baseline trước khi tinh chỉnh phức tạp; không đốt cháy giai đoạn. -->

---
layout: default
background: '#0b0f19'
---

# Lộ Trình Đào Tạo 14 Tuần Toàn Diện GCI World
<div class="text-gray-400 mb-2.5 text-xs">Khung chương trình chuẩn mực của Phòng Nghiên Cứu Matsuo-Iwasawa, Đại Học Tokyo</div>

<div class="grid grid-cols-3 gap-3.5 mb-2.5">
  <div class="card-glass p-3 border-l-4 border-cyan-500">
    <h3 class="text-sm font-bold text-cyan-400 mb-1.5">Giai Đoạn 1: Nền Tảng (Tuần 1–4)</h3>
    <ul class="text-xs text-gray-300 space-y-1 list-disc ml-4">
      <li><b>Tuần 1:</b> Orientation & Data Mindset.</li>
      <li><b>Tuần 2–4:</b> Phân tích & Trực quan hóa dữ liệu (EDA, Pandas, NumPy, Matplotlib, Seaborn).</li>
      <li>Trang bị kỹ năng lập trình dữ liệu tự tin.</li>
    </ul>
  </div>

  <div class="card-glass p-3 border-l-4 border-indigo-500">
    <h3 class="text-sm font-bold text-indigo-400 mb-1.5">Giai Đoạn 2: Học Máy & Thi (Tuần 5–8)</h3>
    <ul class="text-xs text-gray-300 space-y-1 list-disc ml-4">
      <li><b>Tuần 5:</b> Học có giám sát (Linear, Logistic, Trees).</li>
      <li><b>Tuần 6 & 8:</b> Đánh giá mô hình & Feature Engineering.</li>
      <li><b>Tuần 7:</b> Cuộc thi Giữa Kỳ trên Omnicampus LMS.</li>
    </ul>
  </div>

  <div class="card-glass p-3 border-l-4 border-emerald-500">
    <h3 class="text-sm font-bold text-emerald-400 mb-1.5">Giai Đoạn 3: Nâng Cao (Tuần 9–14)</h3>
    <ul class="text-xs text-gray-300 space-y-1 list-disc ml-4">
      <li><b>Tuần 9 & 13:</b> Tiếp thị định lượng & Phân tích khách hàng.</li>
      <li><b>Tuần 10:</b> Cơ sở dữ liệu lớn & SQL.</li>
      <li><b>Tuần 11–12:</b> Học không giám sát & Time Series.</li>
      <li><b>Tuần 14:</b> Final Competition & Xét tuyển Tokyo Tour.</li>
    </ul>
  </div>
</div>

<div class="p-2 bg-indigo-950/40 border border-indigo-500/30 rounded-lg text-xs text-indigo-200 text-center">
  Cơ hội nhận <b>Học bổng Tokyo Study Tour</b> tham quan trực tiếp Đại học Tokyo và các tập đoàn công nghệ hàng đầu Nhật Bản dành cho các học viên đạt thứ hạng xuất sắc!
</div>

<!-- Note: Chương trình 14 tuần thiết kế theo chuẩn giảng dạy của Khoa Kỹ thuật, Đại học Tokyo. -->

---
layout: default
background: '#0b0f19'
---

# Tư Duy Thi Đấu Thực Chiến & Liêm Chính Học Thuật
<div class="text-gray-400 mb-2.5 text-xs">Các quy chuẩn đạo đức và tinh thần học hỏi để đạt hiệu quả cao nhất trong khóa học</div>

<div class="grid grid-cols-2 gap-4 mb-2.5">
  <div class="card-glass p-3">
    <h3 class="text-sm font-bold text-rose-400 mb-1.5">Liêm Chính Học Thuật (Academic Integrity)</h3>
    <ul class="text-xs text-gray-300 space-y-1.5 list-disc ml-4">
      <li>Tuyệt đối không chia sẻ mã nguồn riêng hoặc sao chép bài làm giữa các học viên.</li>
      <li>Không rò rỉ dữ liệu kiểm thử hoặc sử dụng các kỹ thuật gian lận bảng xếp hạng.</li>
      <li>Mọi hành vi vi phạm sẽ bị hủy tư cách học viên và tư cách xét duyệt chứng chỉ UTokyo.</li>
    </ul>
  </div>

  <div class="card-glass p-3">
    <h3 class="text-sm font-bold text-emerald-400 mb-1.5">Tư Duy Thi Đấu (Competitive Mindset)</h3>
    <ul class="text-xs text-gray-300 space-y-1.5 list-disc ml-4">
      <li>Chủ động thử nghiệm nhiều giả thuyết; không nản lòng khi điểm số mô hình sụt giảm.</li>
      <li>Giao lưu học hỏi văn minh qua các kênh thảo luận Slack và diễn đàn hỗ trợ.</li>
      <li>Tập trung vào sự tiến bộ của bản thân qua từng nấc thang cải tiến mô hình.</li>
    </ul>
  </div>
</div>

<div class="p-2.5 bg-gradient-to-r from-indigo-950/60 to-cyan-950/60 rounded-xl border border-indigo-500/40 text-center">
  <div class="text-xs font-bold text-white mb-0.5">Thông Điệp Định Hướng Từ Matsuo Lab</div>
  <p class="text-xs italic text-cyan-200">
    "Data Science is not about writing code; it is about formulating testable hypotheses to solve real human problems."
  </p>
</div>

<!-- Note: Khép lại Buổi 1 Orientation. Bắt đầu chặng đường chinh phục GCI World 2026! -->
