---
layout: cover
background: '#0b0f19'
class: text-center
---

# GCI World 2026 — Buổi 0
<div class="text-xl text-cyan-400 font-semibold mb-4">Khoá Học Tiền Trạm (Preparatory Course)</div>
<div class="text-sm text-gray-400">Xác Suất Thống Kê • Thuật Toán • Tối Ưu Hoá • Minh Chứng Toán Học</div>

<div class="mt-8 flex justify-center gap-4">
  <span class="badge-indigo">26 Slides</span>
  <span class="badge-cyan">Đại học Tokyo</span>
  <span class="badge-emerald">Matsuo Lab</span>
</div>

<!-- Note: Buổi 0 Preparatory Course - Matsuo Lab, UTokyo. Focus on fundamental mathematics and algorithmic foundations. -->

---
layout: default
background: '#0b0f19'
---

# Buổi 0: Trụ Cột Nền Tảng Khoa Học Dữ Liệu
<div class="text-gray-400 mb-2.5 text-xs">Mục tiêu đào tạo & ba miền tri thức cốt lõi theo chuẩn Matsuo Lab</div>

<div class="grid grid-cols-3 gap-3.5">
  <div class="card-glass p-3.5 border-l-4 border-indigo-500">
    <div class="text-base font-bold text-indigo-400 mb-1.5">1. Tư Duy Thống Kê</div>
    <p class="text-xs text-gray-300 leading-snug">
      Kỳ vọng, phương sai, phân phối chuẩn và định lý giới hạn trung tâm (CLT).
    </p>
    <div class="mt-2.5 p-1.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$Z = \frac{X - \mu}{\sigma}$$
    </div>
  </div>

  <div class="card-glass p-3.5 border-l-4 border-cyan-500">
    <div class="text-base font-bold text-cyan-400 mb-1.5">2. Thuật Toán & Độ Phức Tạp</div>
    <p class="text-xs text-gray-300 leading-snug">
      Độ phức tạp tính toán Big-O, cấu trúc dữ liệu mảng liền kề và tối ưu hóa bộ nhớ CPU.
    </p>
    <div class="mt-2.5 p-1.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\mathcal{O}(N) \to \mathcal{O}(1)$$
    </div>
  </div>

  <div class="card-glass p-3.5 border-l-4 border-emerald-500">
    <div class="text-base font-bold text-emerald-400 mb-1.5">3. Đại Số Tuyến Tính</div>
    <p class="text-xs text-gray-300 leading-snug">
      Không gian véc-tơ, ma trận hiệp phương sai và phương trình nghiệm đóng OLS.
    </p>
    <div class="mt-2.5 p-1.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\mathbf{w} = (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\mathbf{y}$$
    </div>
  </div>
</div>

<div class="mt-2.5 p-2.5 bg-indigo-950/40 border border-indigo-500/30 rounded-lg text-xs text-indigo-200">
  <b>Tỷ trọng thành bại:</b> Domain Knowledge (60–70%) xác lập đúng bài toán; Computer Science (20%) hiện thực hoá giải pháp; Math & Statistics (10–20%) đo lường biến thiên và tối ưu hoá hàm mất mát.
</div>

<!-- Note: Ba trụ cột cốt lõi: Domain Knowledge quyết định bài toán, CS hiện thực hóa giải pháp, Math đo lường và tối ưu. -->

---
layout: default
background: '#0b0f19'
---

# Buổi 0: Chu Trình F01 4 Bước Giải Quyết Vấn Đề
<div class="text-gray-400 mb-2.5 text-xs">Mô hình tư duy kỹ thuật chuẩn Matsuo Lab — Chuyển từ lập trình thuần túy sang giải quyết bài toán định lượng</div>

<div class="grid grid-cols-4 gap-3">
  <div class="card-glass p-3 text-center">
    <div class="w-8 h-8 rounded-full bg-indigo-500/20 text-indigo-400 font-bold flex items-center justify-center mx-auto mb-2 text-xs">1</div>
    <div class="font-bold text-indigo-300 text-xs mb-1">Hiểu Vấn Đề</div>
    <div class="text-[11px] text-gray-400 leading-snug">Xác định mục tiêu kinh doanh, biến số mục tiêu và bối cảnh thực tế</div>
  </div>
  <div class="card-glass p-3 text-center">
    <div class="w-8 h-8 rounded-full bg-cyan-500/20 text-cyan-400 font-bold flex items-center justify-center mx-auto mb-2 text-xs">2</div>
    <div class="font-bold text-cyan-300 text-xs mb-1">Lập Mô Hình Toán</div>
    <div class="text-[11px] text-gray-400 leading-snug">Chuyển ngôn ngữ nghiệp vụ thành ma trận, hàm mục tiêu và tiền xử lý dữ liệu</div>
  </div>
  <div class="card-glass p-3 text-center">
    <div class="w-8 h-8 rounded-full bg-emerald-500/20 text-emerald-400 font-bold flex items-center justify-center mx-auto mb-2 text-xs">3</div>
    <div class="font-bold text-emerald-300 text-xs mb-1">Thực Thi Thuật Toán</div>
    <div class="text-[11px] text-gray-400 leading-snug">Viết mã vector hóa với NumPy, Pandas và Scikit-Learn Pipeline</div>
  </div>
  <div class="card-glass p-3 text-center">
    <div class="w-8 h-8 rounded-full bg-amber-500/20 text-amber-400 font-bold flex items-center justify-center mx-auto mb-2 text-xs">4</div>
    <div class="font-bold text-amber-300 text-xs mb-1">Đánh Giá & Tối Ưu</div>
    <div class="text-[11px] text-gray-400 leading-snug">Kiểm tra chỉ số đo lường (MSE, R2, Accuracy) và cải tiến lặp khép kín</div>
  </div>
</div>

<div class="mt-2.5 p-2.5 rounded-xl bg-slate-900/60 border border-slate-800 text-xs text-slate-300">
  <span class="text-cyan-400 font-bold">DeepTutor Scaffolding Prompt:</span> Tại sao một kỹ sư phần mềm xuất sắc vẫn có thể thất bại khi xây dựng mô hình dự báo kinh doanh nếu thiếu tư duy của một Nhà Khoa học Dữ liệu?
</div>

<!-- Note: Chu trình F01 lặp liên tục: đánh giá sai số dẫn tới tái cấu trúc đặc trưng hoặc thu thập dữ liệu mới. -->

---
layout: default
background: '#0b0f19'
---

# Quy Trình Khoa Học Dữ Liệu Chi Tiết
<div class="text-gray-400 mb-2 text-xs">Chu trình lặp khép kín với các đường dẫn phản hồi kiểm soát chất lượng mô hình</div>

```mermaid
flowchart LR
  A["1. Understanding Data<br/>(Khám phá & Thống kê)"] --> B["2. Preprocessing Data<br/>(Làm sạch, Mã hóa, Chuẩn hóa)"]
  B --> C["3. Model Building<br/>(Huấn luyện Hồi quy / Phân loại)"]
  C --> D["4. Model Evaluation<br/>(Đo lường sai số MSE / Accuracy)"]
  D -.->|"Sai số cao: Tái cấu trúc đặc trưng"| B
  D -.->|"Giả thuyết sai: Thu thập dữ liệu mới"| A
  classDef default fill:#1f2937,stroke:#6366f1,stroke-width:2px,color:#f8fafc;
```

<div class="mt-2.5 grid grid-cols-2 gap-3 text-xs text-gray-300">
  <div class="card-glass p-3 border-l-2 border-indigo-400">
    <b class="text-indigo-300 block mb-1">Nguyên Tắc Bất Biến (RFC 2119):</b>
    Tuyệt đối không chuyển sang bước 3 (Huấn luyện Mô hình) khi chưa kiểm toán tính toàn vẹn dữ liệu, phân phối giá trị khuyết và ngoại lai ở bước 1 và bước 2.
  </div>
  <div class="card-glass p-3 border-l-2 border-cyan-400">
    <b class="text-cyan-300 block mb-1">Cơ Chế Phản Hồi Ngược:</b>
    Nếu $R^2$ trên tập kiểm thử thấp, quay lại bước 2 để tạo đặc trưng chéo; nếu toàn bộ giả định bị bác bỏ, quay lại bước 1 để thu thập nguồn dữ liệu mới.
  </div>
</div>

<!-- Note: Quy trình khoa học dữ liệu mang tính lặp (iterative), đòi hỏi kiểm toán chặt chẽ ở các bước tiền xử lý. -->

---
layout: default
background: '#0b0f19'
---

# Phân Loại Dữ Liệu & Thang Đo Biến Số
<div class="text-gray-400 mb-2 text-xs">Nhận diện đúng bản chất dữ liệu quyết định kiến trúc pipeline và mô hình tương ứng</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">
    <h3 class="text-sm font-bold text-cyan-400 mb-1.5">1. Dữ Liệu Có Cấu Trúc vs Phi Cấu Trúc</h3>
    <table class="w-full text-xs text-left text-gray-300 border-collapse">
      <thead>
        <tr class="border-b border-gray-700 text-gray-400">
          <th class="py-0.5">Tiêu chí</th>
          <th class="py-0.5">Có Cấu Trúc</th>
          <th class="py-0.5">Phi Cấu Trúc</th>
        </tr>
      </thead>
      <tbody>
        <tr class="border-b border-gray-800">
          <td class="py-0.5 text-gray-400 font-semibold">Định dạng</td>
          <td class="py-0.5">Dạng bảng (CSV, SQL, Parquet)</td>
          <td class="py-0.5">Tệp tự do (Text, Image, Video)</td>
        </tr>
        <tr class="border-b border-gray-800">
          <td class="py-0.5 text-gray-400 font-semibold">Tỷ trọng</td>
          <td class="py-0.5">~20% dữ liệu doanh nghiệp</td>
          <td class="py-0.5">>80% dữ liệu toàn cầu</td>
        </tr>
        <tr>
          <td class="py-0.5 text-gray-400 font-semibold">Công cụ</td>
          <td class="py-0.5">Pandas, Scikit-learn, XGBoost</td>
          <td class="py-0.5">CNN, Transformers, PyTorch</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="card-glass p-3">
    <h3 class="text-sm font-bold text-amber-400 mb-1.5">2. Thang Đo Biến Số Định Lượng & Định Tính</h3>
    <div class="space-y-1.5 text-xs text-gray-300">
      <div class="p-1.5 bg-slate-900/60 rounded border border-slate-800">
        <b class="text-indigo-300">Biến Định Lượng (Quantitative):</b> Tính toán số học ($+ - \times \div$).
        <ul class="list-disc ml-4 mt-0.5 text-gray-400">
          <li><b>Liên tục:</b> Giá xe, trọng lượng `curb_weight`, tốc độ.</li>
          <li><b>Rời rạc:</b> Số xi-lanh động cơ, số cửa xe, số người.</li>
        </ul>
      </div>
      <div class="p-1.5 bg-slate-900/60 rounded border border-slate-800">
        <b class="text-emerald-300">Biến Định Tính (Qualitative):</b> Nhãn phân loại và thuộc tính.
        <ul class="list-disc ml-4 mt-0.5 text-gray-400">
          <li><b>Danh nghĩa (Nominal):</b> Màu nắp nấm, mùi hương `odor`, loại xăng.</li>
          <li><b>Thứ bậc (Ordinal):</b> Xếp hạng 1–5 sao, trình độ học vấn.</li>
        </ul>
      </div>
    </div>
  </div>
</div>

<div class="mt-2 p-2 bg-rose-950/40 border border-rose-500/30 rounded-lg text-xs text-rose-200">
  <b>Cạm bẫy toán học:</b> Tuyệt đối không tính giá trị trung bình (Mean) cho cột danh nghĩa được gán nhãn số (ví dụ: Nấm ăn được = 1, Nấm độc = 2). Kết quả 1.5 hoàn toàn vô nghĩa!
</div>

<!-- Note: Nhận diện đúng thang đo biến số ngăn ngừa sai lầm toán học cơ bản khi tính toán đặc trưng. -->

---
layout: default
background: '#0b0f19'
---

# Thống Kê Mô Tả: Xu Hướng Tập Trung & Độ Phân Tán
<div class="text-gray-400 mb-2 text-xs">Đo lường tâm điểm và độ phân tán của dữ liệu định lượng</div>

<div class="grid grid-cols-2 gap-3.5">
  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-cyan-400 mb-1.5">1. Đo Lường Xu Hướng Tập Trung</h3>
    <div class="space-y-1.5 text-xs text-gray-300">
      <div class="p-1.5 bg-black/40 rounded">
        <span class="font-bold text-indigo-300">Trung Bình (Mean $\bar{x}$):</span>
        $$\bar{x} = \frac{1}{n}\sum_{i=1}^n x_i$$
        <span class="text-rose-300 text-[11px]">Nhược điểm:</span> Cực kỳ nhạy cảm với các giá trị ngoại lai cực trị.
      </div>
      <div class="p-1.5 bg-black/40 rounded">
        <span class="font-bold text-emerald-300">Trung Vị (Median):</span> Giá trị ở vị trí 50% sau khi sắp xếp.
        <span class="text-emerald-300 block mt-0.5 text-[11px]">Ưu điểm (Robust):</span> Bất biến trước các số liệu dị biệt hai đầu.
      </div>
      <div class="p-1.5 bg-black/40 rounded">
        <span class="font-bold text-amber-300">Yếu Vị (Mode):</span> Giá trị xuất hiện nhiều nhất; đại diện cho biến danh mục.
      </div>
    </div>
  </div>

  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-indigo-400 mb-1.5">2. Đo Lường Độ Phân Tán (Spread)</h3>
    <div class="space-y-1.5 text-xs text-gray-300">
      <div class="p-1.5 bg-black/40 rounded">
        <span class="font-bold text-cyan-300">Phương Sai (Variance $\sigma^2$):</span>
        $$\sigma^2 = \frac{1}{n}\sum_{i=1}^n (x_i - \bar{x})^2$$
        Trung bình bình phương sai lệch; đơn vị bị bình phương.
      </div>
      <div class="p-1.5 bg-black/40 rounded">
        <span class="font-bold text-emerald-300">Độ Lệch Chuẩn (Standard Deviation $\sigma$):</span>
        $$\sigma = \sqrt{\sigma^2} = \sqrt{\frac{1}{n}\sum_{i=1}^n (x_i - \bar{x})^2}$$
        Căn bậc hai đưa độ phân tán về đúng đơn vị đo gốc của biến.
      </div>
    </div>
  </div>
</div>

<div class="mt-2 p-1.5 bg-slate-900/60 rounded border border-slate-800 text-xs text-slate-300">
  <b>Tư duy phản biện:</b> Xét dãy thu nhập $[10, 12, 11, 13, 12, 1000]$ triệu đồng. Trung vị là 12 triệu, trong khi trung bình vọt lên gần 176 triệu. Báo cáo mức sống nên dùng chỉ số nào?
</div>

<!-- Note: Khi phân phối lệch (skewed) hoặc có ngoại lai lớn, trung vị (median) phản ánh trung tâm tốt hơn trung bình. -->

---
layout: default
background: '#0b0f19'
---

# Chuẩn Hóa Đặc Trưng Bằng Z-Score Standardization
<div class="text-gray-400 mb-2 text-xs">Đưa các biến có thang đo khác nhau về cùng phân phối chuẩn với $\mu = 0$ và $\sigma = 1$</div>

<div class="grid grid-cols-2 gap-3 mb-2">
  <div class="card-glass p-3">
    <div class="text-xs font-bold text-cyan-400 mb-1">Công Thức Z-Score</div>
    <div class="text-sm font-mono text-cyan-300">
      $$Z_i = \frac{x_i - \mu}{\sigma}$$
    </div>
    <p class="text-xs text-gray-300 mt-1 leading-snug">
      Tránh tình trạng các đặc trưng có giá trị lớn (như giá xe \$20,000) áp đảo các biến có giá trị nhỏ (dung tích 2.0L) trong tối ưu hóa Gradient Descent.
    </p>
  </div>

  <div class="card-glass p-3">

<div class="text-xs font-bold text-indigo-400 mb-1">Mã Nguồn Scikit-Learn Chuẩn Mực</div>

```python {1-3|4-5}
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print(f"Mean: {X_train_scaled.mean():.2f}, Std: {X_train_scaled.std():.2f}")
```

  </div>
</div>

<DeepDiveAccordion title="Chứng minh Toán học: Tính chất Z-Score & Monotonic Invariance">

<div class="space-y-3">
  <div>
    <div class="font-bold text-cyan-300">1. Chứng Minh Kỳ Vọng & Phương Sai Sau Chuẩn Hóa:</div>
    <p>Áp dụng tính chất tuyến tính của toán tử kỳ vọng và phương sai:</p>
    <p>$$E[Z] = E\left[\frac{X - \mu}{\sigma}\right] = \frac{E[X] - \mu}{\sigma} = \frac{\mu - \mu}{\sigma} = 0$$</p>
    <p>$$\text{Var}(Z) = \text{Var}\left(\frac{X - \mu}{\sigma}\right) = \frac{\text{Var}(X - \mu)}{\sigma^2} = \frac{\sigma^2}{\sigma^2} = 1$$</p>
  </div>
  <div>
    <div class="font-bold text-emerald-300">2. Tính Bất Biến Đơn Điệu Của Decision Tree (Monotonic Invariance):</div>
    <p>Mỗi nút tách cây quyết định chỉ xem xét điều kiện đơn biến: $x_i \le \theta$. Vì ánh xạ $g(x) = \frac{x - \mu}{\sigma}$ là hàm tăng ngặt (với $\sigma > 0$), ta có tương đương logic:</p>
    <p>$$x_i \le \theta \iff Z_i = \frac{x_i - \mu}{\sigma} \le \frac{\theta - \mu}{\sigma} = \theta'$$</p>
    <p>Thứ tự xếp hạng của toàn bộ mẫu không hề thay đổi. Do đó, điểm chia cắt tối ưu về chỉ số Gini Impurity hay Entropy hoàn toàn giữ nguyên 100%!</p>
  </div>
</div>

</DeepDiveAccordion>

<!-- Note: Z-Score đưa các đặc trưng về phân phối chuẩn chuẩn tắc, tối ưu hóa quá trình hội tụ Gradient Descent. -->

---
layout: default
background: '#0b0f19'
---

# Biểu Đồ Hộp (Box Plot) & Phát Hiện Ngoại Lai (IQR)
<div class="text-gray-400 mb-2 text-xs">Gói gọn 5 số tóm tắt thống kê và thiết lập hàng rào toán học Tukey để phát hiện dị biệt</div>

<div class="grid grid-cols-2 gap-3.5">
  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-cyan-400 mb-1.5">1. Năm Chỉ Số Tóm Tắt (Five-Number Summary)</h3>
    <ul class="text-xs text-gray-300 space-y-1 list-disc ml-4">
      <li><b>Min:</b> Giá trị nhỏ nhất không phải là ngoại lai.</li>
      <li><b>Q1 (25th percentile):</b> Trung vị của nửa dưới tập dữ liệu.</li>
      <li><b>Median (Q2 / 50th):</b> Đường kẻ ngang phân vị chính giữa.</li>
      <li><b>Q3 (75th percentile):</b> Trung vị của nửa trên tập dữ liệu.</li>
      <li><b>Khoảng tứ phân vị:</b> $\text{IQR} = Q_3 - Q_1$.</li>
    </ul>

    <div class="mt-2 p-1.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\text{Lower Bound} = Q_1 - 1.5 \times \text{IQR}$$
      $$\text{Upper Bound} = Q_3 + 1.5 \times \text{IQR}$$
    </div>
  </div>

  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-indigo-400 mb-1.5">2. Thực Thi Lọc Ngoại Lai (Car Price Case)</h3>

```python {1-3|4-6}
Q1 = df['price'].quantile(0.25)
Q3 = df['price'].quantile(0.75)
IQR = Q3 - Q1
lower_fence = Q1 - 1.5 * IQR
upper_fence = Q3 + 1.5 * IQR
clean_mask = (df['price'] >= lower_fence) & (df['price'] <= upper_fence)
df_clean = df[clean_mask]
```

<p class="text-xs text-gray-400 mt-1.5">
  Bất kỳ quan sát nào nằm ngoài hai hàng rào Tukey đều được đánh dấu là điểm tròn ngoại lai (Outliers).
</p>

  </div>
</div>

<div class="mt-2 p-2 bg-slate-900/60 rounded border border-slate-800 text-xs text-slate-300">
  <b>Tư duy phản biện:</b> Ngoại lai có nhất thiết là dữ liệu rác? Trong bài toán phát hiện gian lận thẻ tín dụng (Credit Card Fraud), chính ngoại lai mới là tín hiệu quý giá cần bảo tồn!
</div>

<!-- Note: Ngoại lai không hẳn là rác, trong bài toán gian lận (Fraud Detection), ngoại lai chính là đối tượng cần phát hiện. -->

---
layout: default
background: '#0b0f19'
---

# Hệ Số Tương Quan Pearson ($r$) & Cạm Bẫy Nhân Quả
<div class="text-gray-400 mb-2 text-xs">Đo lường mức độ đồng biến thiên tuyến tính giữa hai biến định lượng trong phạm vi $[-1, 1]$</div>

<div class="p-2 bg-black/40 rounded-xl border border-slate-800 text-center mb-2.5">
  $$r_{xy} = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^n (x_i - \bar{x})^2} \sqrt{\sum_{i=1}^n (y_i - \bar{y})^2}} = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y} \in [-1, 1]$$
</div>

<div class="grid grid-cols-3 gap-3">
  <div class="card-glass p-3 text-center border-t-2 border-emerald-400">
    <div class="text-xs font-bold text-emerald-400 mb-1">$r \to +1$ (Thuận)</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Biến này tăng dẫn đến biến kia có xu hướng tăng theo (ví dụ: Dung tích động cơ $\to$ Giá xe tăng).
    </p>
  </div>
  <div class="card-glass p-3 text-center border-t-2 border-cyan-400">
    <div class="text-xs font-bold text-cyan-400 mb-1">$r \to 0$ (Không tuyến tính)</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Không có quan hệ thẳng hàng. Chú ý: Vẫn có thể tồn tại liên hệ phi tuyến hoàn hảo như $y = x^2$.
    </p>
  </div>
  <div class="card-glass p-3 text-center border-t-2 border-rose-400">
    <div class="text-xs font-bold text-rose-400 mb-1">$r \to -1$ (Nghịch)</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Biến này tăng thì biến kia giảm nghịch đảo (ví dụ: Trọng lượng xe tăng $\to$ Tiêu thụ xăng giảm).
    </p>
  </div>
</div>

<div class="mt-2.5 p-2 bg-rose-950/40 border border-rose-500/30 rounded-lg text-xs text-rose-200">
  <b>CẢNH BÁO SỐNG CÒN: Correlation $\neq$ Causation (Tương Quan $\neq$ Nhân Quả)</b><br/>
  Doanh số bán kem tương quan thuận rất cao với số vụ đuối nước ở bãi biển ($r \approx 0.85$). Ăn kem có gây đuối nước không? Biến ẩn thứ ba (Lurking Variable) chính là nhiệt độ mùa hè nắng nóng!
</div>

<!-- Note: Hệ số Pearson chỉ đo lường tương quan tuyến tính, không khẳng định mối quan hệ nhân quả. -->

---
layout: default
background: '#0b0f19'
---

# Phân Phối Xác Suất & Định Lý Giới Hạn Trung Tâm
<div class="text-gray-400 mb-2 text-xs">Nền tảng của suy diễn thống kê: Phân phối chuẩn và quy tắc thực nghiệm Gaussian</div>

<div class="grid grid-cols-2 gap-3.5">
  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-cyan-400 mb-1.5">1. Quy Tắc Thực Nghiệm Gaussian (68–95–99.7)</h3>
    <p class="text-xs text-gray-300 mb-2">
      Đối với một biến ngẫu nhiên tuân theo phân phối chuẩn $\mathcal{N}(\mu, \sigma^2)$:
    </p>
    <div class="space-y-1 text-xs text-gray-300 font-mono">
      <div class="p-1 bg-black/40 rounded flex justify-between">
        <span>[\mu - \sigma, \mu + \sigma]</span>
        <span class="text-cyan-400 font-bold">68.27% dữ liệu</span>
      </div>
      <div class="p-1 bg-black/40 rounded flex justify-between">
        <span>[\mu - 2\sigma, \mu + 2\sigma]</span>
        <span class="text-indigo-400 font-bold">95.45% dữ liệu</span>
      </div>
      <div class="p-1 bg-black/40 rounded flex justify-between">
        <span>[\mu - 3\sigma, \mu + 3\sigma]</span>
        <span class="text-emerald-400 font-bold">99.73% dữ liệu</span>
      </div>
    </div>
    <p class="text-xs text-gray-400 mt-1.5">Vượt ngoài $\pm 3\sigma$ được coi là các biến cố cực hiếm.</p>
  </div>

  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-indigo-400 mb-1.5">2. Định Lý Giới Hạn Trung Tâm (CLT)</h3>
    <p class="text-xs text-gray-300 mb-1.5">
      Dù tổng thể có phân phối bất kỳ (đều, nhị thức hay lệch), phân phối của trung bình mẫu $\bar{X}_n$ sẽ luôn hội tụ về phân phối chuẩn khi kích thước mẫu $n$ đủ lớn ($n \ge 30$):
    </p>
    <div class="p-1.5 bg-black/40 rounded text-center text-xs font-mono text-cyan-300">
      $$\bar{X}_n \xrightarrow{d} \mathcal{N}\left(\mu, \frac{\sigma^2}{n}\right)$$
    </div>
    <p class="text-xs text-gray-400 mt-1.5">
      CLT cho phép chúng ta xây dựng khoảng tin cậy và thực hiện kiểm định giả thuyết ngay cả khi không biết phân phối gốc của dữ liệu.
    </p>
  </div>
</div>

<!-- Note: CLT là nền tảng cho kiểm định giả thuyết và khoảng tin cậy trong thống kê suy diễn. -->

---
layout: default
background: '#0b0f19'
---

# Lập Trình Python & OOP: Case Study Pokemon
<div class="text-gray-400 mb-2 text-xs">Đóng gói dữ liệu (thuộc tính) và hành vi (phương thức) vào trong một thực thể đối tượng</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-cyan-400 mb-1.5">Mã Nguồn Hướng Đối Tượng (OOP)</h3>

```python {1-5|6-10}
class Pokemon:
    def __init__(self, name: str, hp: int, attack_power: int):
        self.name = name                 # Trạng thái (Attributes)
        self.hp = hp
        self.attack_power = attack_power

    def attack(self, target: 'Pokemon') -> None: # Hành vi (Methods)
        target.hp -= self.attack_power
        print(f"{self.name} tấn công {target.name}! HP còn {target.hp}")

pikachu = Pokemon("Pikachu", 100, 25)
charmander = Pokemon("Charmander", 120, 20)
pikachu.attack(charmander)
```

  </div>

  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-indigo-400 mb-1.5">Tư Duy Hướng Đối Tượng Trong Machine Learning</h3>
    <div class="space-y-1.5 text-xs text-gray-300">
      <div>
        <b class="text-cyan-300">Thuộc Tính (Attributes - State):</b>
        Lưu trữ tham số mô hình sau khi học qua con trỏ `self` (ví dụ: `model.coef_`, `model.intercept_`, `scaler.mean_`).
      </div>
      <div>
        <b class="text-emerald-300">Phương Thức (Methods - Behavior):</b>
        Mô tả thuật toán xử lý dữ liệu và dự báo (ví dụ: `.fit()`, `.transform()`, `.predict()`).
      </div>
      <div class="p-1.5 bg-slate-900/60 rounded border border-slate-800">
        <span class="text-amber-400 font-bold">DeepTutor Prompt:</span> Toàn bộ API của Scikit-learn đều kế thừa mẫu thiết kế OOP này để đảm bảo khả năng lắp ghép mô hình linh hoạt vào Pipeline!
      </div>
    </div>
  </div>
</div>

<!-- Note: OOP giúp trừu tượng hóa các thực thể bài toán kinh doanh thành các module phần mềm tái sử dụng. -->

---
layout: default
background: '#0b0f19'
---

# Python Dunder Methods & Scikit-Learn Estimator Design
<div class="text-gray-400 mb-2 text-xs">Xây dựng Transformer tùy biến tuân thủ chuẩn giao diện của Scikit-Learn</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-cyan-400 mb-1.5">1. Các Phương Thức Đặc Biệt (Dunder Methods)</h3>
    <ul class="text-xs text-gray-300 space-y-1 list-disc ml-4">
      <li>`__init__(self, ...)`: Khởi tạo trạng thái ban đầu của đối tượng.</li>
      <li>`__repr__(self)`: Trả về chuỗi đại diện hiển thị mô hình trong console.</li>
      <li>`__call__(self, x)`: Biến thực thể class thành hàm có thể gọi thực thi.</li>
      <li>`__len__(self)` & `__getitem__(self, idx)`: Giúp class hoạt động như dataset index.</li>
    </ul>
  </div>

  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-indigo-400 mb-1.5">2. Custom Scikit-Learn Transformer</h3>

```python {1-4|5-8}
class CustomZScaler:
    def __init__(self):
        self.mean_ = None
        self.std_ = None

    def fit(self, X):
        self.mean_ = X.mean(axis=0)
        self.std_ = X.std(axis=0) + 1e-8
        return self

    def transform(self, X):
        return (X - self.mean_) / self.std_
```

  </div>
</div>

<div class="mt-2.5 p-2 bg-indigo-950/40 border border-indigo-500/30 rounded-lg text-xs text-indigo-200">
  <b>Nguyên tắc thiết kế:</b> Bất kỳ Estimator nào trong Scikit-Learn đều phải hỗ trợ `.fit()` (học tham số) và trả về chính `self`, tạo điều kiện ghép nối chuỗi xử lý tự động trong `Pipeline`.
</div>

<!-- Note: Scikit-learn API nhất quán nhờ tuân thủ chặt chẽ mẫu thiết kế Estimator/Transformer hướng đối tượng. -->

---
layout: default
background: '#0b0f19'
---

# Xử Lý Dữ Liệu Bảng Quan Hệ & Missing Values
<div class="text-gray-400 mb-2 text-xs">Ghép nối bảng dữ liệu phân tán và chiến lược điền khuyết phòng chống rò rỉ thông tin</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-cyan-400 mb-1.5">1. Hợp Nhất Quan Hệ (Case Study Mushroom)</h3>

<p class="text-xs text-gray-300 mb-1.5 leading-snug">
  Ghép bảng ngoại quan (8,124 dòng) với bảng mùi hương (8,120 dòng):
</p>

```python {1-3|4-5}
df_merged = pd.merge(df_appearence, df_odor, on='ID', how='left')
print("Khuyết mùi hương:", df_merged['odor'].isnull().sum()) # 4 dòng
```

<p class="text-xs text-gray-400 mt-1.5 leading-snug">
  Dùng `how='left'` để bảo toàn mẫu; nếu dùng `inner join`, 4 dòng dữ liệu nấm sẽ bị mất âm thầm!
</p>

  </div>

  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-indigo-400 mb-1.5">2. Chiến Lược Điền Khuyết & Phòng Data Leakage</h3>
    <div class="space-y-1.5 text-xs text-gray-300">
      <div>
        <b class="text-cyan-300">Điền khuyết (Imputation):</b> Điền Mean / Median (cho định lượng) hoặc Mode (cho định tính).
      </div>
      <div>
        <b class="text-rose-300">Xóa bỏ (Deletion):</b> Chỉ xóa khi tỷ lệ khuyết cực nhỏ (&lt;1%) để tránh thiên lệch lựa chọn.
      </div>
      <div class="p-1.5 bg-rose-950/40 border border-rose-500/30 rounded text-rose-200">
        <b>Quy tắc vàng:</b> Nếu tính `df['price'].mean()` trước khi chia Train/Test, bạn đã làm rò rỉ phân phối Test vào Train! Luôn tính giá trị điền khuyết CHỈ trên tập Train.
      </div>
    </div>
  </div>
</div>

<!-- Note: Data Leakage xảy ra khi thông tin tập Test vô tình thâm nhập vào quá trình huấn luyện tập Train. -->

---
layout: default
background: '#0b0f19'
---

# Thuật Toán Học Máy: Hồi Quy Tuyến Tính (OLS)
<div class="text-gray-400 mb-2 text-xs">Tìm siêu phẳng tối ưu hóa khoảng cách sai số đến toàn bộ các điểm quan sát</div>

<div class="grid grid-cols-2 gap-3 mb-2">
  <div class="card-glass p-3">
    <div class="text-xs font-bold text-cyan-400 mb-1">Phương Trình Dự Báo & Hàm Mất Mát MSE</div>
    <div class="text-xs font-mono text-cyan-300 space-y-1">
      <div>$$\hat{y} = \mathbf{w}^T \mathbf{x} + b$$</div>
      <div>$$\text{MSE} = \frac{1}{n}\sum_{i=1}^n (y_i - \hat{y}_i)^2$$</div>
    </div>
  </div>

  <div class="card-glass p-3">

<div class="text-xs font-bold text-indigo-400 mb-1">Thực Thi Huấn Luyện OLS</div>

```python {1-3|4-6}
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)
print(f"Weights w: {model.coef_}")
print(f"Intercept b: {model.intercept_:.2f}")
```

  </div>
</div>

<DeepDiveAccordion title="Chứng minh Toán học: Đạo hàm Ma trận & Phương trình chuẩn OLS">

<div class="space-y-3">
  <div>
    <div class="font-bold text-cyan-300">1. Biểu Diễn Hàm Mất Mát Dưới Dạng Vector & Ma Trận:</div>
    <p>$$L(\mathbf{w}) = \frac{1}{n} \|\mathbf{y} - \mathbf{X}\mathbf{w}\|_2^2 = \frac{1}{n} (\mathbf{y} - \mathbf{X}\mathbf{w})^T (\mathbf{y} - \mathbf{X}\mathbf{w})$$</p>
    <p>$$= \frac{1}{n} \left(\mathbf{y}^T \mathbf{y} - 2\mathbf{w}^T \mathbf{X}^T \mathbf{y} + \mathbf{w}^T \mathbf{X}^T \mathbf{X}\mathbf{w}\right)$$</p>
  </div>
  <div>
    <div class="font-bold text-emerald-300">2. Đạo Hàm Gradient Theo Vector Trọng Số $\mathbf{w}$:</div>
    <p>$$\nabla_{\mathbf{w}} L = \frac{2}{n} \left(\mathbf{X}^T \mathbf{X}\mathbf{w} - \mathbf{X}^T \mathbf{y}\right) = \mathbf{0}$$</p>
    <p>Thu được <strong>Phương Trình Chuẩn (Normal Equation)</strong>:</p>
    <p>$$\mathbf{X}^T \mathbf{X}\mathbf{w} = \mathbf{X}^T \mathbf{y} \implies \mathbf{w}^* = (\mathbf{X}^T \mathbf{X})^{-1} \mathbf{X}^T \mathbf{y}$$</p>
  </div>
  <div>
    <div class="font-bold text-amber-300">3. Điều Kiện Khả Nghịch & Ridge Regularization:</div>
    <p>Nghiệm OLS chỉ tồn tại khi $(\mathbf{X}^T \mathbf{X})$ có hạng đầy đủ. Nếu xảy ra đa cộng tuyến, điều chuẩn Ridge $L_2$ thêm $\lambda \mathbf{I}$ để đảm bảo khả nghịch:</p>
    <p>$$\mathbf{w}^* = (\mathbf{X}^T \mathbf{X} + \lambda \mathbf{I})^{-1} \mathbf{X}^T \mathbf{y}$$</p>
  </div>
</div>

</DeepDiveAccordion>

<!-- Note: Phương trình chuẩn giải nghiệm đóng OLS trong O(M^3), phù hợp khi số đặc trưng M vừa phải. -->

---
layout: default
background: '#0b0f19'
---

# Kỹ Thuật Điều Chuẩn: Ridge ($L_2$) vs Lasso ($L_1$)
<div class="text-gray-400 mb-2 text-xs">Kiểm soát độ phức tạp mô hình để phòng chống Overfitting và giải quyết đa cộng tuyến</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3 border-l-4 border-indigo-500">
    <h3 class="text-xs font-bold text-indigo-400 mb-1.5">1. Ridge Regression ($L_2$ Regularization)</h3>
    <div class="p-1.5 bg-black/40 rounded text-xs font-mono text-cyan-300 mb-1.5">
      $$J(\mathbf{w}) = \text{MSE} + \lambda \sum_{j=1}^m w_j^2$$
    </div>
    <ul class="text-xs text-gray-300 space-y-1 list-disc ml-4">
      <li>Co nhỏ các trọng số về gần 0 nhưng không bao giờ triệt tiêu hoàn toàn.</li>
      <li>Giải quyết triệt để lỗi đa cộng tuyến và ma trận suy biến.</li>
      <li>Giữ lại tất cả các biến đặc trưng ban đầu trong mô hình.</li>
    </ul>
  </div>

  <div class="card-glass p-3 border-l-4 border-cyan-500">
    <h3 class="text-xs font-bold text-cyan-400 mb-1.5">2. Lasso Regression ($L_1$ Regularization)</h3>
    <div class="p-1.5 bg-black/40 rounded text-xs font-mono text-cyan-300 mb-1.5">
      $$J(\mathbf{w}) = \text{MSE} + \lambda \sum_{j=1}^m |w_j|$$
    </div>
    <ul class="text-xs text-gray-300 space-y-1 list-disc ml-4">
      <li>Hình học ràng buộc hình thoi ép một số trọng số về <b>đúng bằng 0</b>.</li>
      <li>Đóng vai trò như bộ chọn lọc đặc trưng tự động (Feature Selection).</li>
      <li>Tạo mô hình thưa (Sparse Model), cực kỳ dễ diễn giải kinh doanh.</li>
    </ul>
  </div>
</div>

<div class="mt-2.5 p-2 bg-slate-900/60 rounded border border-slate-800 text-xs text-slate-300">
  <b>Siêu tham số $\lambda$ (Alpha):</b> Khi $\lambda = 0$, mô hình trở về OLS thuần túy; khi $\lambda \to \infty$, mọi trọng số bị ép về 0, gây ra hiện tượng Underfitting.
</div>

<!-- Note: Lasso tạo ma trận thưa (sparse matrix), phù hợp khi tập dữ liệu có rất nhiều đặc trưng gây nhiễu. -->

---
layout: default
background: '#0b0f19'
---

# Phân Loại Bằng Cây Quyết Định (Decision Tree)
<div class="text-gray-400 mb-2 text-xs">Phân tách không gian bằng các phép chia nhị phân đệ quy (Recursive Binary Splitting)</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-cyan-400 mb-1.5">1. Chỉ Số Vẩn Đục Gini (Gini Impurity)</h3>
    <p class="text-xs text-gray-300 mb-1.5">Đo lường độ không đồng nhất tại nút phân chia:</p>
    <div class="p-1.5 bg-black/40 rounded text-xs font-mono text-cyan-300 mb-1.5">
      $$\text{Gini}(D) = 1 - \sum_{k=1}^K p_k^2$$
    </div>
    <p class="text-xs text-gray-300">
      Khi một nút hoàn toàn thuần khiết (chỉ chứa một lớp duy nhất), $p_1 = 1 \implies \text{Gini} = 0$.
    </p>
  </div>

  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-indigo-400 mb-1.5">2. Kiểm Soát Quá Khớp (Hyperparameters)</h3>

```python {1-3|4-6}
from sklearn.tree import DecisionTreeClassifier
# Giới hạn max_depth để cây không học vẹt
clf = DecisionTreeClassifier(max_depth=3, random_state=42)
clf.fit(X_train, y_train)
acc = clf.score(X_test, y_test)
print(f"Test Accuracy: {acc*100:.2f}%")
```

<p class="text-xs text-rose-300 mt-1.5">
  Nếu để `max_depth=None`, cây sẽ chẻ nhánh cho tới khi mỗi lá chỉ chứa 1 điểm dữ liệu -> Train 100% nhưng Test sụp đổ!
</p>

  </div>
</div>

<!-- Note: Giới hạn max_depth giúp ngăn chặn cây học vẹt toàn bộ nhiễu trên tập huấn luyện. -->

---
layout: default
background: '#0b0f19'
---

# Học Tập Kết Hợp: Rừng Ngẫu Nhiên (Random Forest)
<div class="text-gray-400 mb-2 text-xs">Triết lý "Trí tuệ tập thể" — Kết hợp hàng trăm cây quyết định yếu để tạo mô hình mạnh</div>

<div class="grid grid-cols-3 gap-3 mb-2">
  <div class="card-glass p-3 border-t-2 border-indigo-400">
    <div class="text-xs font-bold text-indigo-300 mb-1">1. Bootstrap Aggregating</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Lấy mẫu ngẫu nhiên có hoàn lại (Bootstrap) từ tập dữ liệu gốc để huấn luyện độc lập $B$ cây quyết định khác nhau.
    </p>
  </div>
  <div class="card-glass p-3 border-t-2 border-cyan-400">
    <div class="text-xs font-bold text-cyan-300 mb-1">2. Random Feature Subspace</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Tại mỗi nút tách, chỉ chọn ngẫu nhiên $m = \sqrt{M}$ đặc trưng ứng viên, giúp triệt tiêu sự phụ thuộc vào các biến áp đảo.
    </p>
  </div>
  <div class="card-glass p-3 border-t-2 border-emerald-400">
    <div class="text-xs font-bold text-emerald-300 mb-1">3. Triệt Tiêu Phương Sai</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Tổng hợp kết quả bằng biểu quyết số đông (Voting) hoặc trung bình cộng, giảm mạnh Variance mà không làm tăng Bias.
    </p>
  </div>
</div>

<div class="card-glass p-2.5">

```python {1-3|4-6}
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators=100, max_features='sqrt', random_state=42)
rf.fit(X_train, y_train)
train_acc = rf.score(X_train, y_train)
test_acc = rf.score(X_test, y_test)
print(f"Train Acc: {train_acc*100:.2f}%, Test Acc: {test_acc*100:.2f}%")
```

</div>

<!-- Note: Random Forest giảm mạnh phương sai (variance) mà không làm tăng độ chệch (bias). -->

---
layout: default
background: '#0b0f19'
---

# Học Không Giám Sát: Phân Cụm K-Means
<div class="text-gray-400 mb-2 text-xs">Tự động gom nhóm các điểm dữ liệu tương đồng theo khoảng cách hình học</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-cyan-400 mb-1.5">1. Chu Trình 4 Bước Hội Tụ</h3>
    <ol class="text-xs text-gray-300 space-y-1 list-decimal ml-4">
      <li><b>Khởi tạo:</b> Đặt ngẫu nhiên $K$ tâm cụm $\mathbf{c}_1, \dots, \mathbf{c}_K$.</li>
      <li><b>Phân gán:</b> Gán mỗi điểm vào tâm cụm gần nhất:
        $$d(\mathbf{x}, \mathbf{c}) = \sqrt{\sum_{j=1}^m (x_j - c_j)^2}$$
      </li>
      <li><b>Cập nhật:</b> Tính lại tọa độ tâm bằng trung bình cộng các điểm trong cụm.</li>
      <li><b>Lặp lại:</b> Tiếp tục cho đến khi vị trí các tâm hội tụ.</li>
    </ol>
  </div>

  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-indigo-400 mb-1.5">2. Thực Thi & Phương Pháp Khuỷu Tay</h3>

```python {1-3|4-6}
from sklearn.cluster import KMeans
# Bắt buộc chuẩn hóa dữ liệu trước khi chạy K-Means
kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
clusters = kmeans.fit_predict(X_scaled)
print(f"Tâm cụm: {kmeans.cluster_centers_.shape}")
print(f"Tổng phương sai nội cụm (Inertia): {kmeans.inertia_:.2f}")
```

<p class="text-xs text-gray-400 mt-1.5">
  Xác định số cụm $K$ tối ưu bằng phương pháp "Khuỷu tay" (Elbow Method) tại điểm Inertia giảm chậm lại.
</p>

  </div>
</div>

<!-- Note: Chuẩn hóa dữ liệu trước K-Means là điều kiện tiên quyết để các trục tọa độ có trọng số bình đẳng. -->

---
layout: default
background: '#0b0f19'
---

# Giảm Chiều Dữ Liệu: Phân Tích Thành Phần Chính (PCA)
<div class="text-gray-400 mb-2 text-xs">Chiếu trực giao ma trận đặc trưng lên các trục bảo toàn tối đa phương sai</div>

<div class="grid grid-cols-3 gap-3 mb-2">
  <div class="card-glass p-3 border-t-2 border-indigo-400">
    <div class="text-xs font-bold text-indigo-300 mb-1">1. Khử Đa Cộng Tuyến</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Chuyển đổi các đặc trưng ban đầu có tương quan thành các Thành phần Chính (PC) trực giao và độc lập tuyến tính.
    </p>
  </div>
  <div class="card-glass p-3 border-t-2 border-cyan-400">
    <div class="text-xs font-bold text-cyan-300 mb-1">2. Giữ Tối Đa Thông Tin</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Trục $PC_1$ giữ lượng biến thiên lớn nhất; trục $PC_2$ vuông góc và giữ lượng biến thiên lớn thứ nhì.
    </p>
  </div>
  <div class="card-glass p-3 border-t-2 border-emerald-400">
    <div class="text-xs font-bold text-emerald-300 mb-1">3. Trực Quan Hóa 2D/3D</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Chiếu không gian phức tạp 50 chiều xuống mặt phẳng 2D để quan sát sự phân tách giữa các nhóm mẫu.
    </p>
  </div>
</div>

<div class="card-glass p-2.5">

```python {1-3|4-6}
from sklearn.decomposition import PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)
evr = pca.explained_variance_ratio_
print(f"PC1 giải thích: {evr[0]*100:.1f}%, PC2 giải thích: {evr[1]*100:.1f}%")
print(f"Tổng phương sai bảo toàn: {evr.sum()*100:.1f}%")
```

</div>

<!-- Note: PCA nén chiều hiệu quả nhưng đánh đổi tính diễn giải trực tiếp của các biến ban đầu. -->

---
layout: default
background: '#0b0f19'
---

# Kỷ Nguyên Mới: Học Tự Giám Sát, LLM & Transformer
<div class="text-gray-400 mb-2 text-xs">Từ bỏ việc gán nhãn thủ công tốn kém — Mô hình tự tạo nhãn giám sát từ chính cấu trúc văn bản</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-cyan-400 mb-1.5">1. Next-Token Prediction & Self-Attention</h3>
    <p class="text-xs text-gray-300 mb-1.5">
      Bản chất của các mô hình như GPT/Gemini là học phân phối xác suất có điều kiện của từ tiếp theo:
    </p>
    <div class="p-1.5 bg-black/40 rounded text-center text-xs font-mono text-cyan-300 mb-1.5">
      $$P(w_t \mid w_1, w_2, \dots, w_{t-1})$$
    </div>
    <div class="p-1.5 bg-black/40 rounded text-center text-xs font-mono text-indigo-300">
      $$\text{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \text{softmax}\left(\frac{\mathbf{Q}\mathbf{K}^T}{\sqrt{d_k}}\right)\mathbf{V}$$
    </div>
  </div>

  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-indigo-400 mb-1.5">2. Lộ Trình Huấn Luyện 2 Giai Đoạn</h3>
    <div class="space-y-1.5 text-xs text-gray-300">
      <div class="p-1.5 bg-slate-900/60 rounded border border-slate-800">
        <b class="text-indigo-300">Giai đoạn 1 (Pre-training):</b> Tiền huấn luyện tự giám sát trên kho ngữ liệu khổng lồ (Web, sách, mã nguồn) để hấp thụ tri thức thế giới.
      </div>
      <div class="p-1.5 bg-slate-900/60 rounded border border-slate-800">
        <b class="text-emerald-300">Giai đoạn 2 (Post-training):</b> Tinh chỉnh theo chỉ dẫn con người (SFT) và học tăng cường từ phản hồi (RLHF) để an toàn và hữu ích.
      </div>
    </div>
  </div>
</div>

<div class="mt-2.5 p-2 bg-slate-900/60 rounded border border-slate-800 text-xs text-slate-300">
  <b>Tư duy phản biện:</b> Hiện tượng ảo giác (Hallucination) bắt nguồn từ bản chất mô hình chỉ tối ưu hóa phân phối xác suất tiếp theo mà không có hệ quy chiếu chân lý thực tế khách quan!
</div>

<!-- Note: Hiện tượng ảo giác (hallucination) xuất phát từ bản chất mô hình chỉ tối ưu hóa phân phối xác suất tiếp theo. -->

---
layout: default
background: '#0b0f19'
---

# Thực Chiến Workshop 1: Hồi Quy Dự Đoán Giá Xe (Cơ Bản)
<div class="text-gray-400 mb-2 text-xs">Các cấp độ thực hành 0 đến 2 trên tập dữ liệu xe hơi `Car_Price_Data.csv` (205 dòng)</div>

<div class="grid grid-cols-3 gap-3">
  <div class="card-glass p-3 border-t-2 border-indigo-400">
    <div class="text-xs font-bold text-indigo-300 mb-1">Level 0: Baseline Model</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Nạp dữ liệu bảng. Huấn luyện hồi quy đơn biến từ `engine_size` dự đoán giá xe `price`.
    </p>
  </div>
  <div class="card-glass p-3 border-t-2 border-cyan-400">
    <div class="text-xs font-bold text-cyan-300 mb-1">Level 1: EDA & Tương Quan</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Vẽ biểu đồ phân tán Scatter Plot. Đo lường hệ số Pearson $r$ giữa các thông số động cơ và giá xe.
    </p>
  </div>
  <div class="card-glass p-3 border-t-2 border-emerald-400">
    <div class="text-xs font-bold text-emerald-300 mb-1">Level 2: Train/Test Split</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Tách dữ liệu 80/20. Huấn luyện hồi quy đa biến với `engine_size`, `curb_weight`, `city_mpg`.
    </p>
  </div>
</div>

<div class="mt-2.5 card-glass p-2.5">

```python {1-3|4-6}
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
lr = LinearRegression().fit(X_train, y_train)
print(f"Train R2: {lr.score(X_train, y_train):.3f}")
print(f"Test R2: {lr.score(X_test, y_test):.3f}")
```

</div>

<!-- Note: Workshop 1 Car Price rèn luyện kỹ năng xây dựng đường ống hồi quy hoàn chỉnh từ dữ liệu thực tế. -->

---
layout: default
background: '#0b0f19'
---

# Thực Chiến Workshop 1: Lọc Ngoại Lai & Tối Ưu Hóa Pipeline
<div class="text-gray-400 mb-2 text-xs">Các cấp độ thực hành 3 và 4: Nâng cao điểm số khái quát hóa trên tập kiểm thử</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-cyan-400 mb-1.5">Level 3: Xử Lý Ngoại Lai Dị Biệt</h3>

<p class="text-xs text-gray-300 mb-1.5 leading-snug">
  Áp dụng bộ lọc boolean loại bỏ các điểm dữ liệu dị biệt (xe nhẹ giá siêu đắt):
</p>

```python {1-3|4-5}
clean_mask = ~((df['curb_weight'] <= 3000) & (df['price'] >= 30000))
df_clean = df[clean_mask]
print(f"Đã loại bỏ {len(df) - len(df_clean)} mẫu dị biệt")
```

  </div>

  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-indigo-400 mb-1.5">Level 4: Pipeline Hoàn Thiện & Nghiệm Thu</h3>

```python {1-3|4-6}
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('regressor', LinearRegression())
])
pipeline.fit(X_train_clean, y_train_clean)
print(f"Test R2: {pipeline.score(X_test, y_test):.3f}")
```

  </div>
</div>

<div class="mt-2.5 p-2 bg-emerald-950/40 border border-emerald-500/30 rounded-lg text-xs text-emerald-200">
  <b>Definition of Done (DoD Workshop 1):</b> Mô hình hoàn thiện phải đạt $R^2 \ge 0.70$ trên tập Test mà không bị rò rỉ dữ liệu qua bước chuẩn hóa.
</div>

<!-- Note: Loại bỏ điểm ngoại lai bất thường giúp mô hình hồi quy OLS tránh bị lệch đường siêu phẳng. -->

---
layout: default
background: '#0b0f19'
---

# Thực Chiến Workshop 2: Pipeline Phân Loại Nấm Độc
<div class="text-gray-400 mb-2 text-xs">Các cấp độ thực hành 0 và 1 trên bộ dữ liệu nấm `Mushroom` (8,124 dòng)</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-cyan-400 mb-1.5">Level 0: Dummy Encoding & Cây Quyết Định</h3>

<p class="text-xs text-gray-300 mb-1.5 leading-snug">
  Áp dụng `drop_first=True` để mã hóa thuộc tính hình thái và huấn luyện cây quyết định:
</p>

```python {1-3|4-6}
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
df_encoded = pd.get_dummies(df, drop_first=True, dtype=int)
X = df_encoded.drop(columns=['poisonous'])
y = df_encoded['poisonous']
tree = DecisionTreeClassifier(max_depth=3).fit(X, y)
```

  </div>

  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-indigo-400 mb-1.5">Level 1: Kiểm Toán Dữ Liệu Khuyết</h3>

<p class="text-xs text-gray-300 mb-1.5 leading-snug">
  Kiểm tra số lượng `null` và đánh giá mất mát thông tin khi xóa bỏ:
</p>

```python {1-3|4-5}
missing_series = df.isnull().sum()
print("Cột khuyết:", missing_series[missing_series > 0])
df_dropped = df.dropna()
print(f"Số dòng sau khi drop: {len(df_dropped)}")
```

  </div>
</div>

<div class="mt-2 p-2 bg-slate-900/60 rounded border border-slate-800 text-xs text-slate-300">
  <b>Đánh giá cẩn trọng:</b> Việc xóa bỏ dữ liệu khuyết không suy tính có thể làm sai lệch phân phối và bỏ sót các loài nấm kịch độc quý hiếm!
</div>

<!-- Note: Mã hóa drop_first=True giúp triệt tiêu hoàn toàn cạm bẫy đa cộng tuyến Dummy Variable Trap. -->

---
layout: default
background: '#0b0f19'
---

# Thực Chiến Workshop 2: Điền Khuyết Mode & Hợp Nhất Quan Hệ
<div class="text-gray-400 mb-2 text-xs">Các cấp độ thực hành 2 và 3: Bảo toàn kích thước mẫu và liên kết dữ liệu quan hệ</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-cyan-400 mb-1.5">Level 2: Điền Khuyết Bằng Yếu Vị (Mode)</h3>

```python {1-3|4-5}
mode_odor = df['odor'].mode()[0]
df['odor'] = df['odor'].fillna(mode_odor)
print(f"Khuyết sau khi điền: {df['odor'].isnull().sum()}")
```

<p class="text-xs text-gray-400 mt-1.5 leading-snug">
  Điền khuyết bằng Yếu vị giúp giữ nguyên toàn bộ 8,124 mẫu quan sát mà không làm biến dạng tỷ lệ nhãn.
</p>

  </div>

  <div class="card-glass p-3">

<h3 class="text-xs font-bold text-indigo-400 mb-1.5">Level 3: Hợp Nhất Quan Hệ & Phát Hiện Dòng Lệch</h3>

```python {1-3|4-6}
df_merged = pd.merge(df_appearence, df_odor, on='ID', how='left')
missing_ids = df_merged[df_merged['odor'].isnull()]['ID']
print(f"4 ID bị lệch mùi hương: {missing_ids.tolist()}")
df_merged['odor'] = df_merged['odor'].fillna(mode_odor)
```

  </div>
</div>

<div class="mt-2 p-2 bg-rose-950/40 border border-rose-500/30 rounded-lg text-xs text-rose-200">
  <b>Ý nghĩa sinh tử trong y tế:</b> Đoán nhầm nấm độc thành ăn được (False Negative) là chết người so với việc đoán nhầm nấm ăn được thành độc (False Positive). Do đó Recall và False Negative là các chỉ số sống còn!
</div>

<!-- Note: Trong y tế và độc chất học, độ nhạy Recall và False Negative là chỉ số sống còn. -->

---
layout: default
background: '#0b0f19'
---

# Tổng Kết Toàn Diện Buổi 0 & Bộ Tiêu Chí Nghiệm Thu
<div class="text-gray-400 mb-2 text-xs">Bạn đã làm chủ hoàn chỉnh hộp công cụ cơ bản của một Nhà Khoa học Dữ liệu thực thụ</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-cyan-400 mb-1.5">Thu Hoạch Năng Lực Buổi 0</h3>
    <ul class="text-xs text-gray-300 space-y-1 list-disc ml-4">
      <li>Quy trình 4 bước chuẩn Khoa học Dữ liệu (Chu trình F01).</li>
      <li>Thống kê mô tả: Mean, Median, Mode, Variance, SD, Z-Score, Box Plot & Pearson $r$.</li>
      <li>Kỹ thuật phần mềm: Python OOP, Dunder methods, Scikit-learn Pipeline.</li>
      <li>Thuật toán máy học: OLS Regression, Ridge/Lasso, Decision Trees, Random Forest, K-Means, PCA, LLM.</li>
    </ul>
  </div>

  <div class="card-glass p-3">
    <h3 class="text-xs font-bold text-emerald-400 mb-1.5">Bộ Tiêu Chí Nghiệm Thu (Definition of Done)</h3>
    <ul class="text-xs text-gray-300 space-y-1 list-disc ml-4">
      <li>Chạy thông suốt toàn bộ 2 Notebook Workshop Car Price & Mushroom.</li>
      <li>Mô hình Hồi quy Car Price: Đạt $R^2 \ge 0.70$ trên tập Test.</li>
      <li>Mô hình Phân loại Mushroom: Đạt Accuracy & Recall $\ge 95\%$.</li>
      <li>Không rò rỉ dữ liệu (No Data Leakage) qua các bước chuẩn hóa và điền khuyết.</li>
    </ul>
  </div>
</div>

<div class="mt-2.5 p-2 bg-indigo-950/40 border border-indigo-500/30 rounded-lg text-xs text-indigo-200">
  <b>Bước đệm tiến vào Buổi 1:</b> Từ các công cụ kỹ thuật toán học này, Buổi 1 sẽ đưa bạn vào tư duy kinh doanh định lượng, xử lý Dark Data và thiết lập Bánh đà dữ liệu cạnh tranh.
</div>

<!-- Note: Hoàn thành đầy đủ 2 workshop chuẩn bị nền tảng vững vàng để bước vào Buổi 1 Orientation. -->

---
layout: default
background: '#0b0f19'
---

# Kỷ Luật Thực Chiến, Lời Khuyên Hành Động & Q&A
<div class="text-gray-400 mb-2 text-xs">Các nguyên tắc sắt để thành công trong chương trình đào tạo GCI World 2026</div>

<div class="grid grid-cols-3 gap-3 mb-2">
  <div class="card-glass p-3 text-center border-t-2 border-indigo-400">
    <div class="text-xs font-bold text-indigo-300 mb-1">1. Luôn Khám Phá EDA</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Không bao giờ ném dữ liệu thô vào mô hình mà chưa vẽ biểu đồ và kiểm tra tính toàn vẹn.
    </p>
  </div>
  <div class="card-glass p-3 text-center border-t-2 border-cyan-400">
    <div class="text-xs font-bold text-cyan-300 mb-1">2. Khóa Kín Tập Test</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Mọi bước điền khuyết, co giãn thang đo đều chỉ được học từ Train để tránh rò rỉ dữ liệu.
    </p>
  </div>
  <div class="card-glass p-3 text-center border-t-2 border-emerald-400">
    <div class="text-xs font-bold text-emerald-300 mb-1">3. Viết Tay Công Thức</div>
    <p class="text-[11px] text-gray-300 leading-snug">
      Vẽ sơ đồ và tự tay biến đổi đại số ma trận trước khi gõ những dòng mã đầu tiên.
    </p>
  </div>
</div>

<div class="p-2.5 bg-gradient-to-r from-indigo-950/60 to-cyan-950/60 rounded-xl border border-indigo-500/40 text-center">
  <div class="text-xs font-bold text-white mb-0.5">Thông Điệp Hành Động Từ Giáo Sư Yutaka Matsuo</div>
  <p class="text-xs italic text-cyan-200">
    "Đừng chỉ đọc code — Hãy mở vở viết tay, vẽ lại sơ đồ tư duy và công thức toán học trước khi gõ dòng code đầu tiên!"
  </p>
</div>

<div class="mt-2 text-center text-xs text-gray-400">
  Sẵn sàng cho phiên Hỏi & Đáp (Q&A) • Chuyển giao sang Buổi 1 Orientation
</div>

<!-- Note: Khép lại Buổi 0 Preparatory Course. Sẵn sàng tiến vào Buổi 1 Orientation & Data Mindset. -->
