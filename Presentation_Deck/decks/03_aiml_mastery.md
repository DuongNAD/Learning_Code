---
layout: cover
background: '#0b0f19'
class: text-center
---

# AI & Data Science Mastery
<div class="text-xl text-emerald-400 font-semibold mb-4">Chương Trình Chuyên Sâu 10 Module Toàn Diện</div>
<div class="text-sm text-gray-400">Từ Nền Tảng Hồi Quy Đến Deep Learning & MLOps Triển Khai Thực Tế</div>

<div class="mt-8 flex justify-center gap-4">
  <span class="badge-indigo">10 Modules</span>
  <span class="badge-cyan">33 Micro-Slides</span>
  <span class="badge-emerald">Interactive Quizzes</span>
  <span class="badge-amber">NumPy SIMD</span>
</div>

<!-- Note: AI/ML Mastery - 10 Core Modules. Comprehensive curriculum from classical regression to deep learning and high-performance computing. -->

---
layout: default
background: '#0b0f19'
---

# Lộ Trình 10 Module AI & ML Mastery
<div class="text-gray-400 mb-2.5 text-xs">Hệ thống kiến thức chuẩn hóa từ toán nền tảng đến kiến trúc AI hiện đại</div>

<div class="grid grid-cols-2 gap-3.5">
  <div class="card-glass p-3 border-l-4 border-indigo-500">
    <div class="text-xs font-bold text-indigo-400">M01-M03: Supervised Foundations & Metrics</div>
    <div class="text-xs text-gray-300 mt-1 leading-snug">Linear Regression, Logistic Regression, Decision Trees, Precision/Recall, ROC-AUC.</div>
    <div class="mt-1.5 text-xs font-mono text-cyan-300">$$\mathcal{L}_{MSE} = \frac{1}{N}\sum_{i=1}^N (y_i - \hat{y}_i)^2$$</div>
  </div>
  <div class="card-glass p-3 border-l-4 border-cyan-500">
    <div class="text-xs font-bold text-cyan-400">M04-M06: Ensemble, SVM & Unsupervised</div>
    <div class="text-xs text-gray-400 mt-1 leading-snug">Random Forest, Gradient Boosting (XGBoost/LightGBM), SVM Kernels, K-Means & PCA.</div>
    <div class="mt-1.5 text-xs font-mono text-cyan-300">$$\min_{\mathbf{w}, b} \frac{1}{2}\|\mathbf{w}\|^2 + C\sum_{i=1}^N \xi_i$$</div>
  </div>
  <div class="card-glass p-3 border-l-4 border-emerald-500">
    <div class="text-xs font-bold text-emerald-400">M07-M08: Neural Networks & Deep Learning</div>
    <div class="text-xs text-gray-400 mt-1 leading-snug">Multilayer Perceptron, Backpropagation, Activation Functions, CNN & Sequence Models.</div>
    <div class="mt-1.5 text-xs font-mono text-cyan-300">$$\mathbf{a}^{(l)} = \sigma(\mathbf{W}^{(l)}\mathbf{a}^{(l-1)} + \mathbf{b}^{(l)})$$</div>
  </div>
  <div class="card-glass p-3 border-l-4 border-amber-500">
    <div class="text-xs font-bold text-amber-400">M09-M10: NumPy Optimization & MLOps</div>
    <div class="text-xs text-gray-400 mt-1 leading-snug">Memory Contiguity, SIMD Vectorization, Zero-Copy Broadcasting, Feature Engineering.</div>
    <div class="mt-1.5 text-xs font-mono text-cyan-300">$$\text{Stride} = 0 \implies \text{Zero-Copy RAM Expansion}$$</div>
  </div>
</div>

<!-- Note: 10-Module Roadmap from fundamental linear models to advanced deep learning architectures and high-performance NumPy optimization. -->

---
layout: default
background: '#0b0f19'
---

# Module 01: Hồi Quy Tuyến Tính (Linear Regression) & OLS
<div class="text-gray-400 mb-2 text-xs">Nghiệm đóng OLS Normal Equation và tối ưu hóa sai số bình phương trung bình</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">
    <div class="text-xs font-bold text-indigo-400 mb-1.5 uppercase tracking-wide">Ẩn Dụ Thực Tế & Bản Chất Toán Học</div>
    <p class="text-xs text-gray-300 leading-relaxed">
      Tương tự như việc người thợ may kéo thước đo: mỗi đặc trưng (diện tích, vị trí) đóng góp một trọng số nhất định vào giá nhà. OLS tìm đường thẳng cực tiểu hóa tổng bình phương sai số.
    </p>
    <div class="mt-2 p-2 bg-black/40 rounded-lg text-xs font-mono text-cyan-300">
      $$\mathbf{w} = (\mathbf{X}^T \mathbf{X})^{-1} \mathbf{X}^T \mathbf{y}$$
    </div>
    <div class="mt-1.5 text-xs text-gray-400">
      Độ phức tạp nghịch đảo ma trận OLS: $\mathcal{O}(D^3 + D^2 N)$ với $N$ mẫu, $D$ chiều.
    </div>
  </div>

  <div class="card-glass p-3">
    <div class="text-xs font-bold text-cyan-400 mb-1.5 uppercase tracking-wide">Thực Thi Chuẩn Mực Với Scikit-Learn</div>

```python {1-3|4-7}
from sklearn.linear_model import LinearRegression

# Khởi tạo và huấn luyện mô hình OLS
model = LinearRegression()
model.fit(X_train, y_train)

# Dự báo và trích xuất tham số
y_pred = model.predict(X_test)
print(f"Trọng số w: {model.coef_}")
print(f"Hệ số bias b: {model.intercept_}")
```

    <div class="mt-1.5 p-1.5 bg-amber-500/10 border border-amber-500/20 rounded text-xs text-amber-300">
      Cạm bẫy: Cần kiểm tra hiện tượng đa cộng tuyến bằng chỉ số VIF trước khi chạy OLS.
    </div>
  </div>
</div>

<!-- Note: Linear regression with OLS normal equation solution. Gradient descent used when matrix inversion is computationally intractable. -->

---
layout: default
background: '#0b0f19'
---

# Trực Quan Hóa Hàm Mất Mát & Gradient Descent
<div class="text-gray-400 mb-1.5 text-xs">Bộ tinh chỉnh tham số tương tác: Quan sát quá trình hội tụ hoặc phân kỳ của thuật toán</div>

<LossCurveExplorer :initialLr="0.1" />

<!-- Note: Interactive parameter tuner for gradient descent. Adjust learning rate to explore smooth convergence, oscillation, and overshooting. -->

---
layout: default
background: '#0b0f19'
---

# Bức Tranh AI, ML & Phân Loại Bài Toán
<div class="text-gray-400 mb-4">Phân định ranh giới giữa Supervised và Unsupervised Learning trong kỷ nguyên số</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4 border-l-4 border-indigo-500">
    <div class="text-xs font-bold text-indigo-400 uppercase mb-2">Học Có Giám Sát (Supervised)</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Dữ liệu có nhãn chỉ dẫn $y$. Học sinh ôn tập có sẵn đề thi và lời giải chuẩn.
    </p>
    <ul class="text-xs text-gray-300 space-y-1">
      <li>• <b>Hồi quy (Regression):</b> Target $y$ là số thực liên tục (Giá nhà, nhiệt độ).</li>
      <li>• <b>Phân loại (Classification):</b> Target $y$ là nhãn danh mục rời rạc (Spam, bệnh lý).</li>
    </ul>
    <div class="mt-3 p-2 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$y \in \mathbb{R} \quad \longleftrightarrow \quad y \in \{0, 1, \dots, C-1\}$$
    </div>
  </div>

  <div class="card-glass p-4 border-l-4 border-cyan-500">
    <div class="text-xs font-bold text-cyan-400 uppercase mb-2">Học Không Giám Sát (Unsupervised)</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Dữ liệu không có nhãn. Nhà thám hiểm tự phân loại khoáng vật trong hang tối.
    </p>
    <ul class="text-xs text-gray-300 space-y-1">
      <li>• <b>Phân cụm (Clustering):</b> Tự động gom nhóm khách hàng theo hành vi tương đồng.</li>
      <li>• <b>Giảm chiều (PCA):</b> Nén 100 đặc trưng xuống 2-3 chiều để trực quan hóa.</li>
    </ul>
    <div class="mt-3 p-2 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\mathbf{X} \in \mathbb{R}^{N \times D} \implies \mathbf{Z} \in \mathbb{R}^{N \times K} \quad (K \ll D)$$
    </div>
  </div>
</div>

<!-- Note: Clear separation between supervised target prediction and unsupervised latent structure discovery. -->

---
layout: default
background: '#0b0f19'
---

# Thử Thách Phản Xạ: Module 01 Checkpoint
<div class="text-gray-400 mb-4">Kiểm tra tư duy phòng chống Data Leakage và quản lý dữ liệu trong Machine Learning</div>

<InteractiveQuiz
  question="Hành vi nào dưới đây gây ra lỗi nghiêm trọng Data Leakage (Rò rỉ dữ liệu)?"
  :options="['Gọi scaler.fit_transform() trên X_train và scaler.transform() trên X_test', 'Tính giá trị trung bình của toàn bộ dữ liệu để điền ô trống trước khi phân chia train/test', 'Đặt random_state=42 để kết quả phân chia có thể tái lập', 'Sử dụng stratify=y khi chia dữ liệu phân loại mất cân bằng']"
  :answer="1"
  explanation="Chính xác! Điền missing value bằng trung bình của toàn bộ dữ liệu trước khi chia sẽ khiến thông tin của tập Test bị rò rỉ vào tập Train, tạo điểm số cao ảo."
  badge="Module 01 Checkpoint"
 />

<!-- Note: Interactive quiz checkpoint reinforcing data integrity and preventing test leakage. -->

---
layout: default
background: '#0b0f19'
---

# Module 02: Hồi Quy Logistic & Phân Loại Nhị Phân
<div class="text-gray-400 mb-4">Ánh xạ Logit, hàm kích hoạt Sigmoid và mô hình hóa xác suất phân loại</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">Ẩn Dụ Chiếc Phễu Cao Su & Hàm Sigmoid</div>
    <p class="text-xs text-gray-300 leading-relaxed">
      Đường thẳng tuyến tính có thể cho ra kết quả từ $-\infty$ đến $+\infty$. Hàm Sigmoid như một chiếc phễu cao su bóp nghẹt mọi con số vô tận về khoảng an toàn $[0, 1]$ biểu diễn xác suất.
    </p>
    <div class="mt-3 p-3 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\sigma(z) = \frac{1}{1 + e^{-z}}, \quad P(y=1|\mathbf{x}) = \sigma(\mathbf{w}^T \mathbf{x} + b)$$
    </div>
    <div class="mt-2 text-xs text-slate-400">
      Khi $z \to +\infty \Rightarrow \sigma(z) \to 1$; khi $z \to -\infty \Rightarrow \sigma(z) \to 0$; khi $z=0 \Rightarrow \sigma(z)=0.5$.
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">Thực Thi Với Scikit-Learn</div>

```python {1-3|4-8}
from sklearn.linear_model import LogisticRegression

# Khởi tạo bộ phân loại nhị phân
clf = LogisticRegression(C=1.0, max_iter=1000)
clf.fit(X_train_scaled, y_train)

# Xuất xác suất phần trăm từng lớp
probs = clf.predict_proba(X_test_scaled)
print(f"Xác suất [Lớp 0, Lớp 1]:\n{probs[:3]}")
```

    <div class="mt-2 p-2 bg-indigo-500/10 border border-indigo-500/20 rounded text-xs text-indigo-300">
      Tham số $C$ là nghịch đảo của hệ số phạt Regularization ($C = 1/\lambda$). Giảm $C$ giúp chống Overfitting.
    </div>
  </div>
</div>

<!-- Note: Logistic regression converts linear log-odds into bounded probabilities via the sigmoid function. -->

---
layout: default
background: '#0b0f19'
---

# Hàm Mất Mát Binary Cross-Entropy (Log-Loss)
<div class="text-gray-400 mb-4">Cơ chế phạt theo logarit tự nhiên và tối ưu hóa ngưỡng quyết định</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-emerald-400 mb-2 uppercase tracking-wide">Bản Chất Toán Học Log-Loss</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Hàm mất mát Binary Cross-Entropy đo lường khoảng cách phân phối xác suất. Nếu mô hình tự tin đoán sai ($y=1$ mà $\hat{y} \to 0$), giá trị phạt sẽ tiệm cận $+\infty$.
    </p>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\mathcal{L}_{BCE} = -\frac{1}{N}\sum_{i=1}^N \left[ y_i \log(\hat{y}_i) + (1 - y_i) \log(1 - \hat{y}_i) \right]$$
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-amber-400 mb-2 uppercase tracking-wide">Điều Chỉnh Ngưỡng Quyết Định (Threshold)</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Ngưỡng mặc định là $0.5$. Trong các bài toán y tế hoặc phát hiện gian lận ngân hàng, hạ ngưỡng xuống $0.2 - 0.3$ giúp tăng mạnh chỉ số Recall.
    </p>

```python {1-4}
# Tùy biến ngưỡng quyết định từ 0.5 xuống 0.3
y_prob = clf.predict_proba(X_test_scaled)[:, 1]
custom_threshold = 0.3
y_custom_pred = (y_prob >= custom_threshold).astype(int)
```

  </div>
</div>

<!-- Note: Binary cross-entropy penalizes confident wrong predictions asymptotically. Threshold tuning shifts precision/recall trade-off. -->

---
layout: default
background: '#0b0f19'
---

# Thử Thách Phản Xạ: Module 02 Checkpoint
<div class="text-gray-400 mb-4">Củng cố hiểu biết về cơ chế hoạt động của hàm Sigmoid và tham số Regularization</div>

<InteractiveQuiz
  question="Trong Logistic Regression, vai trò cốt lõi của tham số C là gì?"
  :options="['C là số lượng lớp phân loại của bài toán', 'C là nghịch đảo của hệ số phạt Regularization (C = 1 / lambda), giảm C giúp mô hình đơn giản hơn', 'C là tốc độ học Learning Rate của thuật toán Gradient Descent', 'C là số lượng cây quyết định tối đa được tạo ra']"
  :answer="1"
  explanation="Chính xác! C là Inverse of Regularization Strength. Giá trị C càng nhỏ thì lực cản Regularization càng mạnh, giúp co nhỏ trọng số w và chống quá khớp."
  badge="Module 02 Checkpoint"
 />

<!-- Note: Reinforcing regularization hyperparameter semantics in scikit-learn. -->

---
layout: default
background: '#0b0f19'
---

# Module 03: Cây Quyết Định (Decision Tree) & Gini Impurity
<div class="text-gray-400 mb-4">Cấu trúc rẽ nhánh phân cấp, độ vẩn đục Gini và lượng mất mát thông tin Entropy</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">Ẩn Dụ Trò Chơi 20 Câu Hỏi</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Cây quyết định liên tục thử nghiệm mọi đặc trưng và ngưỡng cắt để tìm ra điểm chia làm cho dữ liệu ở nhánh con tinh khiết nhất (Purity cao nhất).
    </p>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300 space-y-2">
      <div>$$\text{Gini} = 1 - \sum_{i=1}^C p_i^2$$</div>
      <div>$$\text{Entropy} = -\sum_{i=1}^C p_i \log_2(p_i)$$</div>
    </div>
    <div class="mt-2 text-xs text-gray-400">
      Khi $\text{Gini} = 0$, nút hoàn toàn tinh khiết 100% cùng một lớp.
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">Thực Thi & Trực Quan Cây Quyết Định</div>

```python {1-3|4-8}
from sklearn.tree import DecisionTreeClassifier, plot_tree

# Khởi tạo cây kiểm soát độ sâu
tree = DecisionTreeClassifier(max_depth=3, criterion='gini')
tree.fit(X_train, y_train)

# Kiểm tra độ quan trọng đặc trưng
print(f"Feature Importances:\n{tree.feature_importances_}")
```

    <div class="mt-2 p-2 bg-emerald-500/10 border border-emerald-500/20 rounded text-xs text-emerald-300">
      Đặc tính quý giá: Decision Tree hoàn toàn không bị ảnh hưởng bởi việc scale dữ liệu hay sự xuất hiện của ngoại lai trên biến đầu vào!
    </div>
  </div>
</div>

<!-- Note: Decision trees split recursively by maximizing information gain or minimizing Gini impurity. Scale-invariant. -->

---
layout: default
background: '#0b0f19'
---

# Bệnh Nan Y Overfitting & Kỹ Thuật Tỉa Cành (Pruning)
<div class="text-gray-400 mb-4">Khắc phục hiện tượng học vẹt dữ liệu huấn luyện bằng các ràng buộc cấu trúc cây</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4 border-l-4 border-amber-500">
    <div class="text-xs font-bold text-amber-400 uppercase mb-2">Ẩn Dụ Học Sinh Học Vẹt</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Học sinh học thuộc lòng từng dấu chấm dấu phẩy trong sách giáo khoa (Train Score 100%), nhưng khi đi thi gặp đề đổi số một chút là không làm được gì (Test Score 40%).
    </p>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\text{Overfitting}: \text{Error}_{\text{train}} \approx 0 \quad \text{nhưng} \quad \text{Error}_{\text{test}} \gg 0$$
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 uppercase mb-2">3 Tham Số Tỉa Cành Tiên Quyết (Pre-Pruning)</div>
    <ul class="text-xs text-gray-300 space-y-2 mb-3">
      <li>• `max_depth`: Giới hạn độ sâu tối đa (thường đặt từ 3 đến 7 tầng).</li>
      <li>• `min_samples_split`: Số lượng mẫu tối thiểu để được phép rẽ nhánh tiếp.</li>
      <li>• `min_samples_leaf`: Số lượng mẫu tối thiểu bắt buộc phải có ở một chiếc lá.</li>
    </ul>

```python {1-5}
good_tree = DecisionTreeClassifier(
    max_depth=5,
    min_samples_split=20,
    min_samples_leaf=10,
    random_state=42
)
```

  </div>
</div>

<!-- Note: Unconstrained decision trees grow until pure leaves, memorizing noise. Pre-pruning bounds complexity to preserve generalization. -->

---
layout: default
background: '#0b0f19'
---

# Rừng Ngẫu Nhiên: Bagging & Feature Subsampling
<div class="text-gray-400 mb-4">Kết hợp sức mạnh đa dạng của tập hợp các cây quyết định không tương quan</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">Ẩn Dụ Hội Chẩn Y Khoa 100 Chuyên Gia</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Thay vì tin vào một bác sĩ duy nhất (dễ mang định kiến cá nhân), bệnh viện tập hợp 100 chuyên gia cùng thảo luận và bỏ phiếu bầu đa số.
    </p>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\hat{y}_{\text{RF}} = \text{mode} \{ \hat{y}_1, \hat{y}_2, \dots, \hat{y}_B \}$$
    </div>
    <div class="mt-2 text-xs text-gray-400">
      Mỗi nút chỉ chọn ngẫu nhiên $\sqrt{D}$ đặc trưng để các cây độc lập góc nhìn (Uncorrelated).
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">Thực Thi Huấn Luyện Đa Nhân CPU</div>

```python {1-3|4-8}
from sklearn.ensemble import RandomForestClassifier

# Khởi tạo rừng ngẫu nhiên 200 cây
rf = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    random_state=42,
    n_jobs=-1 # Tận dụng tối đa đa nhân CPU
)
rf.fit(X_train, y_train)
```

    <div class="mt-2 text-xs text-gray-400">
      Phương sai tổng thể giảm mạnh theo hệ số $1/B$ nhờ cơ chế Bootstrap Aggregation.
    </div>
  </div>
</div>

<!-- Note: Random Forest reduces variance dramatically via bagging and feature subsampling without increasing bias. -->

---
layout: default
background: '#0b0f19'
---

# Thử Thách Phản Xạ: Module 03 Checkpoint
<div class="text-gray-400 mb-4">Đánh giá khả năng phân biệt giữa Bagging thông thường và Random Forest</div>

<InteractiveQuiz
  question="Điểm khác biệt cốt lõi giữa Random Forest và phương pháp Bagging thông thường trên Cây quyết định là gì?"
  :options="['Random Forest chọn ngẫu nhiên một tập con đặc trưng tại mỗi nhánh rẽ (Feature Subsampling) để các cây không bị tương quan', 'Random Forest huấn luyện các cây theo thứ tự sửa sai tuần tự', 'Random Forest bắt buộc phải chuẩn hóa dữ liệu trước khi huấn luyện', 'Random Forest chỉ áp dụng được cho bài toán phân loại nhị phân']"
  :answer="0"
  explanation="Chính xác! Feature Subsampling giúp các cây trong Random Forest độc lập và đa dạng góc nhìn, triệt tiêu phương sai Overfitting."
  badge="Module 03 Checkpoint"
 />

<!-- Note: Testing conceptual foundation of feature subsampling in ensemble variance reduction. -->

---
layout: default
background: '#0b0f19'
---

# Module 04: Thuật Toán Tăng Cường Độ Dốc (Gradient Boosting)
<div class="text-gray-400 mb-4">Cơ chế học tuần tự: Khớp các cây yếu vào phần dư sai số (Residual Fitting)</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">Ẩn Dụ Người Bắn Cung Sửa Lệch Tâm</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Khác với Random Forest (các cây độc lập), Gradient Boosting là chuỗi chuyên gia sửa sai: Người thứ hai chỉ tập trung bắn trúng phần mà người thứ nhất đã bắn trượt.
    </p>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300 space-y-2">
      <div>$$r_{i, m} = -\left[\frac{\partial \mathcal{L}(y_i, F(x_i))}{\partial F(x_i)}\right]_{F=F_{m-1}}$$</div>
      <div>$$F_m(x) = F_{m-1}(x) + \eta \cdot h_m(x)$$</div>
    </div>
    <div class="mt-2 text-xs text-gray-400">
      Trong đó $\eta \in (0, 1]$ là tốc độ học (Shrinkage) giúp kiểm soát bước nhảy.
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">Bộ Ba Sát Thủ Bảng: XGB, LGBM & CatBoost</div>
    <ul class="text-xs text-gray-300 space-y-2">
      <li>• <b>XGBoost:</b> Tối ưu hóa chuỗi Taylor bậc 2 của hàm mất mát, cắt tỉa cây thông minh.</li>
      <li>• <b>LightGBM:</b> Phát triển theo lá (Leaf-wise), Histogram binning siêu tốc, tiết kiệm 80% RAM.</li>
      <li>• <b>CatBoost:</b> Ordered Boosting chống rò rỉ mục tiêu, xử lý biến danh mục tự động.</li>
    </ul>
    <div class="mt-3 p-2 bg-amber-500/10 border border-amber-500/20 rounded text-xs text-amber-300">
      Dữ liệu bảng thực tế từ 10.000 đến hàng triệu dòng: Gradient Boosting luôn đánh bại Deep Learning!
    </div>
  </div>
</div>

<!-- Note: Gradient boosting trains weak learners sequentially against pseudo-residuals. King of tabular benchmarks. -->

---
layout: default
background: '#0b0f19'
---

# Thực Hành Pipeline Phân Loại Toàn Diện (`classification.py`)
<div class="text-gray-400 mb-4">Tích hợp Stratified Split, GridSearchCV và tuần tự hóa mô hình chuẩn MLOps</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-emerald-400 mb-2 uppercase tracking-wide">Quy Trình 5 Bước Chuẩn Mực</div>
    <ol class="text-xs text-gray-300 space-y-1.5 list-decimal pl-4">
      <li>Nạp dữ liệu <code>diabetes.csv</code>, tách biến mục tiêu <code>Outcome</code>.</li>
      <li>Chia tập với <code>stratify=y</code> bảo toàn tỷ lệ nhãn.</li>
      <li>Thử nghiệm nhanh baseline bằng <code>RandomForestClassifier</code>.</li>
      <li>Tối ưu hóa siêu tham số bằng <code>GridSearchCV</code> qua 5-Fold CV.</li>
      <li>Đóng gói cả <code>model</code> và <code>scaler</code> vào file pickle để phục vụ suy luận.</li>
    </ol>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">Mã Nguồn Thực Chiến</div>

```python {1-4|5-8}
from sklearn.model_selection import GridSearchCV
import pickle

params = {'n_estimators': [100, 300], 'max_depth': [5, 10]}
grid = GridSearchCV(rf, param_grid=params, cv=5, scoring='f1', n_jobs=-1)
grid.fit(X_train_scaled, y_train)

# Đóng gói an toàn
with open('model.pkl', 'wb') as f:
    pickle.dump([grid.best_estimator_, scaler], f)
```

  </div>
</div>

<!-- Note: Complete classification engineering pipeline with hyperparameter search and atomic persistence. -->

---
layout: default
background: '#0b0f19'
---

# Thử Thách Phản Xạ: Module 04 Checkpoint
<div class="text-gray-400 mb-4">Kiểm tra hiểu biết về sự khác biệt giữa hai trường phái Ensemble: Bagging vs Boosting</div>

<InteractiveQuiz
  question="Cơ chế học của thuật toán Gradient Boosting khác với Random Forest như thế nào?"
  :options="['Gradient Boosting huấn luyện các cây độc lập song song và lấy trung bình', 'Gradient Boosting xây dựng các cây tuần tự, mỗi cây mới học cách bù đắp phần dư (residual) của các cây trước', 'Gradient Boosting chỉ sử dụng một cây duy nhất có độ sâu vô hạn', 'Gradient Boosting không sử dụng hàm mất mát']"
  :answer="1"
  explanation="Chính xác! Boosting là quá trình học tuần tự (sequential learning), cây sau sửa sai cho cây trước thông qua gradient của hàm mất mát."
  badge="Module 04 Checkpoint"
 />

<!-- Note: Solidifying sequential residual fitting vs parallel bootstrap aggregation. -->

---
layout: default
background: '#0b0f19'
---

# Module 05: Máy Vector Hỗ Trợ (Support Vector Machines)
<div class="text-gray-400 mb-4">Siêu phẳng phân tách lề cực đại (Maximum Margin), Support Vectors và Hinge Loss</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">Ẩn Dụ Dải Đất Đệm An Toàn Giữa Hai Bộ Tộc</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      SVM không chỉ tìm bất kỳ đường ranh giới nào, mà tìm dải đất trống (Margin) rộng nhất có thể giữa hai bên. Vị trí ranh giới chỉ phụ thuộc vào các điểm nằm sát biên (Support Vectors).
    </p>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\min_{\mathbf{w}, b} \frac{1}{2}\|\mathbf{w}\|^2 + C \sum_{i=1}^N \max(0, 1 - y_i(\mathbf{w}^T \mathbf{x}_i + b))$$
    </div>
    <div class="mt-2 text-xs text-gray-400">
      Hàm mất mát Hinge Loss phạt tuyến tính các điểm vi phạm lề an toàn.
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">Kernel Trick Phi Tuyến & RBF Kernel</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Khi dữ liệu không thể phân tách tuyến tính ở không gian gốc, hàm nhân Kernel chiếu dữ liệu lên không gian vô hạn chiều mà không cần tính toán tọa độ thật.
    </p>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$K(\mathbf{x}, \mathbf{x}') = \exp(-\gamma \|\mathbf{x} - \mathbf{x}'\|^2)$$
    </div>

```python {1-3}
from sklearn.svm import SVC
# Bắt buộc phải scale dữ liệu trước khi train SVM!
svm = SVC(kernel='rbf', C=1.0, gamma='scale')
svm.fit(X_train_scaled, y_train)
```

  </div>
</div>

<!-- Note: Support Vector Machines maximize separation margin. Kernel trick enables non-linear decision boundaries via implicit feature mapping. -->

---
layout: default
background: '#0b0f19'
---

# Thử Thách Phản Xạ: Module 05 Checkpoint
<div class="text-gray-400 mb-4">Kiểm tra hiểu biết cốt lõi về bản chất hình học của thuật toán Support Vector Machine</div>

<InteractiveQuiz
  question="Trong thuật toán SVM, yếu tố nào quyết định trực tiếp vị trí và khoảng cách lề của siêu phẳng phân tách?"
  :options="['Tất cả các điểm dữ liệu trong tập train', 'Chỉ các điểm dữ liệu nằm sát lề siêu phẳng nhất (Support Vectors)', 'Trọng tâm của các cụm dữ liệu', 'Các điểm ngoại lai nằm xa nhất']"
  :answer="1"
  explanation="Chính xác! Đúng như tên gọi, chỉ các Support Vectors (các điểm sát lề) mới quyết định siêu phẳng. Di chuyển các điểm khác không làm thay đổi ranh giới."
  badge="Module 05 Checkpoint"
 />

<!-- Note: Verifying geometric intuition of support vectors determining the separating hyperplane. -->

---
layout: default
background: '#0b0f19'
---

# Module 06: Học Không Giám Sát (Unsupervised Learning) & PCA
<div class="text-gray-400 mb-4">Phân cụm K-Means, cực tiểu hóa WCSS và giải phẫu phân rã ma trận PCA</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">K-Means: Cực Tiểu Hóa Biến Thiên Nội Cụm (WCSS)</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      Khởi tạo $K$ tâm cụm, lặp lại: Gán điểm vào tâm cụm gần nhất theo khoảng cách Euclid $\to$ Tính lại tọa độ tâm cụm bằng trung bình cộng.
    </p>
    <div class="p-2.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\text{WCSS} = \sum_{k=1}^K \sum_{\mathbf{x}_i \in S_k} \|\mathbf{x}_i - \boldsymbol{\mu}_k\|^2$$
    </div>
    <div class="mt-2 text-xs text-gray-400">
      Dùng phương pháp Elbow Method hoặc Silhouette Score để chọn $K$ tối ưu.
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">PCA: Ma Trận Hiệp Phương Sai & SVD</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      Tìm các trục trực giao mới có phương sai lớn nhất. Chụp ảnh tượng 3D lên ảnh 2D giữ lại tối đa thông tin hình thể.
    </p>
    <div class="p-2.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\mathbf{\Sigma} = \frac{1}{N-1}\mathbf{X}^T\mathbf{X}, \quad \mathbf{\Sigma}\mathbf{v} = \lambda\mathbf{v}$$
    </div>

```python {1-3}
from sklearn.decomposition import PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)
print(f"Variance ratio: {pca.explained_variance_ratio_.sum():.2%}")
```

  </div>
</div>

<!-- Note: K-Means minimizes intra-cluster variance. PCA projects data onto orthogonal eigenvectors of maximum variance. -->

---
layout: default
background: '#0b0f19'
---

# Hệ Thống Gợi Ý (Recommendation System) & Cosine Similarity
<div class="text-gray-400 mb-4">Đo lường độ tương đồng góc phương vị giữa các vector thể loại và hành vi người dùng</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-emerald-400 mb-2 uppercase tracking-wide">Hai Trường Phái Gợi Ý Chủ Đạo</div>
    <ul class="text-xs text-gray-300 space-y-2">
      <li>• <b>Content-Based Filtering:</b> Gợi ý dựa trên đặc tính sản phẩm (Thích phim bắn súng $\to$ Gợi ý phim cùng thể loại).</li>
      <li>• <b>Collaborative Filtering:</b> Gợi ý dựa trên hành vi tương đồng giữa người dùng (Người có gu giống bạn thích món A $\to$ Gợi ý món A).</li>
    </ul>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">Công Thức Độ Tương Đồng Cosine</div>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300 mb-2">
      $$\text{Cosine}(\mathbf{A}, \mathbf{B}) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \|\mathbf{B}\|} = \frac{\sum A_i B_i}{\sqrt{\sum A_i^2}\sqrt{\sum B_i^2}}$$
    </div>

```python {1-3}
from sklearn.metrics.pairwise import cosine_similarity
# Đo góc giữa các vector TF-IDF không bị ảnh hưởng độ dài
sim_matrix = cosine_similarity(tfidf_matrix)
```

  </div>
</div>

<!-- Note: Cosine similarity measures directional alignment rather than Euclidean distance, making it invariant to document length. -->

---
layout: default
background: '#0b0f19'
---

# Thử Thách Phản Xạ: Module 06 Checkpoint
<div class="text-gray-400 mb-4">Kiểm tra điều kiện tiên quyết khi áp dụng thuật toán giảm chiều dữ liệu PCA</div>

<InteractiveQuiz
  question="Bước BẮT BUỘC đầu tiên phải làm trước khi áp dụng thuật toán giảm chiều dữ liệu PCA là gì?"
  :options="['Chuẩn hóa dữ liệu về trung bình 0 bằng StandardScaler', 'Xóa bỏ toàn bộ các biến danh mục', 'Chạy thử nghiệm mô hình với Random Forest', 'Cắt tỉa các điểm ngoại lai bằng IQR']"
  :answer="0"
  explanation="Chính xác! PCA tìm hướng có phương sai lớn nhất. Nếu không chuẩn hóa qua StandardScaler, biến có đơn vị số học lớn sẽ thống trị hoàn toàn thuật toán."
  badge="Module 06 Checkpoint"
 />

<!-- Note: Emphasizing data standardization as a prerequisite for principal component analysis. -->

---
layout: default
background: '#0b0f19'
---

# Module 07: Mạng Nơ-ron & Nền Tảng Deep Learning
<div class="text-gray-400 mb-4">Kiến trúc Multilayer Perceptron: Lan truyền xuôi (Forward Pass) và biểu diễn ma trận</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">Mô Phỏng Nơ-ron Sinh Học Sang Toán Học</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Nơ-ron nhân tạo nhận các tín hiệu đầu vào $a^{[l-1]}$, nhân với ma trận trọng số $W^{[l]}$, cộng độ lệch bias $b^{[l]}$ và đi qua hàm kích hoạt phi tuyến $\sigma$.
    </p>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300 space-y-2">
      <div>$$\mathbf{z}^{[l]} = \mathbf{W}^{[l]}\mathbf{a}^{[l-1]} + \mathbf{b}^{[l]}$$</div>
      <div>$$\mathbf{a}^{[l]} = \sigma(\mathbf{z}^{[l]})$$</div>
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">Các Tầng Biểu Diễn Trừu Tượng</div>
    <ul class="text-xs text-gray-300 space-y-2">
      <li>• <b>Tầng đầu vào (Input Layer):</b> Nhận các đặc trưng thô $X$.</li>
      <li>• <b>Tầng ẩn (Hidden Layers):</b> Học các biểu diễn đặc trưng cấp cao phi tuyến.</li>
      <li>• <b>Tầng đầu ra (Output Layer):</b> Dự đoán nhãn xác suất (Softmax/Sigmoid).</li>
    </ul>
    <div class="mt-3 p-2 bg-indigo-500/10 border border-indigo-500/20 rounded text-xs text-indigo-300">
      Định lý xấp xỉ phổ quát (Universal Approximation Theorem): Mạng nơ-ron chỉ cần 1 tầng ẩn đủ rộng có thể xấp xỉ mọi hàm liên tục.
    </div>
  </div>
</div>

<!-- Note: Multilayer perceptron architecture and mathematical matrix propagation across successive affine transformations. -->

---
layout: default
background: '#0b0f19'
---

# Lan Truyền Ngược (Backpropagation) & Hàm Kích Hoạt
<div class="text-gray-400 mb-4">Quy tắc đạo hàm chuỗi (Chain Rule) và khắc phục biến mất đạo hàm (Vanishing Gradient)</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-emerald-400 mb-2 uppercase tracking-wide">Quy Tắc Đạo Hàm Chuỗi (Chain Rule)</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Backpropagation truyền đạo hàm sai số từ tầng ra ngược về các tầng trước để cập nhật từng trọng số $W$ bằng thuật toán Gradient Descent:
    </p>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\frac{\partial \mathcal{L}}{\partial \mathbf{W}^{[l]}} = \frac{\partial \mathcal{L}}{\partial \mathbf{z}^{[l]}} \cdot (\mathbf{a}^{[l-1]})^T, \quad \mathbf{W} \leftarrow \mathbf{W} - \alpha \frac{\partial \mathcal{L}}{\partial \mathbf{W}}$$
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-amber-400 mb-2 uppercase tracking-wide">Hàm Kích Hoạt Phi Tuyến & Giải Pháp ReLU</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      Sigmoid gây triệt tiêu đạo hàm khi mạng quá sâu vì đạo hàm $\sigma'(z) \le 0.25$. ReLU giải quyết triệt để nút thắt này:
    </p>
    <div class="p-2.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\text{ReLU}(z) = \max(0, z) \implies \frac{d}{dz}\text{ReLU}(z) = 1 \quad (z > 0)$$
    </div>
    <div class="mt-2 text-xs text-gray-400">
      Các biến thể hiện đại: Leaky ReLU ($\max(\alpha z, z)$), GELU (trong Transformer LLM).
    </div>
  </div>
</div>

<!-- Note: Backpropagation leverages multivariable calculus chain rule. ReLU preserves gradient flow across deep networks. -->

---
layout: default
background: '#0b0f19'
---

# Thử Thách Phản Xạ: Module 07 Checkpoint
<div class="text-gray-400 mb-4">Củng cố hiểu biết toán học về thuật toán Lan truyền ngược trong mạng nơ-ron</div>

<InteractiveQuiz
  question="Trong huấn luyện mạng nơ-ron nhân tạo, thuật toán Lan truyền ngược (Backpropagation) thực chất là gì?"
  :options="['Ứng dụng quy tắc đạo hàm chuỗi (Chain Rule) để tính gradient của hàm mất mát theo từng trọng số W', 'Đảo ngược thứ tự các dòng trong tập dữ liệu', 'Phương pháp nén mạng nơ-ron thành cây quyết định', 'Thuật toán loại bỏ các nơ-ron có trọng số âm']"
  :answer="0"
  explanation="Chính xác! Backpropagation dùng Chain Rule của giải tích vi tích phân để truyền đạo hàm từ lớp đầu ra ngược về các lớp ẩn, điều chỉnh trọng số ngược hướng dốc."
  badge="Module 07 Checkpoint"
 />

<!-- Note: Verifying calculus chain rule foundations of backpropagation. -->

---
layout: default
background: '#0b0f19'
---

# Module 08: Đánh Giá Mô Hình & Thước Đo Hiệu Năng
<div class="text-gray-400 mb-4">Thước đo hồi quy (MAE, MSE, RMSE, R²) và cạm bẫy Accuracy trên dữ liệu mất cân bằng</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">Thước Đo Hồi Quy: MAE vs RMSE vs R²</div>
    <ul class="text-xs text-gray-300 space-y-1.5 mb-2">
      <li>• <b>MAE:</b> Trung bình sai số tuyệt đối, trực quan, cùng đơn vị tiền tệ.</li>
      <li>• <b>RMSE:</b> Căn bậc hai của MSE, phạt nặng các dự đoán hớ nặng.</li>
      <li>• <b>$R^2$ Score:</b> Tỷ lệ biến thiên được giải thích bởi mô hình.</li>
    </ul>
    <div class="p-2.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}, \quad \text{MAE} = \frac{1}{N}\sum |y_i - \hat{y}_i|$$
    </div>
  </div>

  <div class="card-glass p-4 border-l-4 border-rose-500">
    <div class="text-xs font-bold text-rose-400 mb-2 uppercase tracking-wide">Cạm Bẫy Accuracy Trên Dữ Liệu Imbalanced</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      Trong 100 người khám có 1 người bệnh. Mô hình luôn in "Bạn khỏe mạnh" đạt Accuracy 99%, nhưng đã giết chết 1 người bệnh!
    </p>
    <div class="p-2.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\text{Confusion Matrix} = \begin{bmatrix} \text{TN} & \text{FP} \\ \text{FN} & \text{TP} \end{bmatrix}$$
    </div>
    <div class="mt-2 text-xs text-rose-300">
      Khi tỷ lệ lệch $\ge 80/20$: Lập tức vứt bỏ Accuracy, chuyển sang F1 và ROC-AUC!
    </div>
  </div>
</div>

<!-- Note: Regression metrics MAE/RMSE/R2 and the fatal fallacy of accuracy under extreme class imbalance. -->

---
layout: default
background: '#0b0f19'
---

# Cuộc Chiến Precision vs Recall & Đường Cong ROC-AUC
<div class="text-gray-400 mb-4">Đánh đổi giữa thẩm phán và cảnh sát; diện tích dưới đường cong ROC trên mọi ngưỡng</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">Precision vs Recall & Điểm F1</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      Precision như thẩm phán (thà tha nhầm không kết án oan). Recall như cảnh sát (thà bắt nhầm không để lọt tội phạm).
    </p>
    <div class="p-2.5 bg-black/40 rounded text-xs font-mono text-cyan-300 space-y-1">
      <div>$$\text{Precision} = \frac{\text{TP}}{\text{TP}+\text{FP}}, \quad \text{Recall} = \frac{\text{TP}}{\text{TP}+\text{FN}}$$</div>
      <div>$$\text{F1} = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$</div>
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">Đường Cong ROC & Diện Tích AUC</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      ROC quét tương quan giữa TPR và FPR trên mọi nấc ngưỡng xác suất $0 \to 1$. AUC đo lường chất lượng xếp hạng độc lập ngưỡng.
    </p>
    <div class="p-2.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\text{TPR} = \frac{\text{TP}}{\text{TP}+\text{FN}}, \quad \text{FPR} = \frac{\text{FP}}{\text{FP}+\text{TN}}$$
    </div>
    <div class="mt-2 text-xs text-gray-400">
      $\text{AUC} = 1.0$: Hoàn hảo tuyệt đối; $\text{AUC} = 0.5$: Vô dụng, tung đồng xu.
    </div>
  </div>
</div>

<!-- Note: Precision/Recall trade-off and threshold-independent performance measurement with ROC-AUC. -->

---
layout: default
background: '#0b0f19'
---

# Thử Thách Phản Xạ: Module 08 Checkpoint
<div class="text-gray-400 mb-4">Vận dụng tiêu chuẩn đánh giá mô hình vào bài toán y tế cứu người thực tế</div>

<InteractiveQuiz
  question="Trong bài toán chẩn đoán sớm bệnh ung thư từ phim chụp X-quang phổi, chỉ số nào dưới đây bắt buộc phải được ưu tiên cao nhất?"
  :options="['Accuracy (Độ chính xác tổng thể)', 'Precision (Độ chuẩn xác)', 'Recall (Độ thu hồi / Độ nhạy)', 'Specificity (Độ đặc hiệu)']"
  :answer="2"
  explanation="Chính xác! Trong chẩn đoán y tế, chỉ số Recall bắt buộc phải ưu tiên số 1 để giảm thiểu tối đa ca bỏ sót bệnh nhân (False Negative)."
  badge="Module 08 Checkpoint"
 />

<!-- Note: Medical screening domain requirements prioritizing Recall over Precision to minimize false negatives. -->

---
layout: default
background: '#0b0f19'
---

# Module 09: Kỹ Thuật Đặc Trưng & Tiền Xử Lý Dữ Liệu
<div class="text-gray-400 mb-4">Điền khuyết, xử lý ngoại lai IQR/Z-score, chuẩn hóa StandardScaler và mã hóa One-Hot</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">Điền Khuyết & Xử Lý Ngoại Lai Outliers</div>
    <ul class="text-xs text-gray-300 space-y-1.5 mb-2">
      <li>• <b>Median:</b> Lựa chọn số 1 cho biến số thực tế, lì lợm trước ngoại lai.</li>
      <li>• <b>KNNImputer:</b> Tìm $K$ láng giềng gần nhất để nội suy giá trị khuyết.</li>
      <li>• <b>IQR Capping:</b> $[Q_1 - 1.5 \times \text{IQR}, Q_3 + 1.5 \times \text{IQR}]$, dùng <code>np.clip</code>.</li>
    </ul>
    <div class="p-2 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$z_i = \frac{x_i - \mu}{\sigma}, \quad \text{Ngoại lai khi } |z_i| > 3$$
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">StandardScaler vs Mã Hóa One-Hot</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      StandardScaler đưa biến về trung bình bằng 0, độ lệch chuẩn bằng 1. Bắt buộc cho KNN, SVM, K-Means và Neural Networks.
    </p>
    <div class="p-2 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$x_{\text{scaled}} = \frac{x - \mu}{\sigma}$$
    </div>
    <div class="mt-2 text-xs text-amber-300">
      Bẫy Dummy Trap: Luôn dùng <code>drop='first'</code> trong OneHotEncoder cho các mô hình tuyến tính để tránh đa cộng tuyến hoàn hảo!
    </div>
  </div>
</div>

<!-- Note: Comprehensive feature engineering pipeline: missing value imputation, outlier detection, scaling, and categorical encoding. -->

---
layout: default
background: '#0b0f19'
---

# Kỹ Thuật SMOTE & Thiết Kế Pipeline Chuyên Nghiệp
<div class="text-gray-400 mb-4">Cân bằng mẫu nhân tạo SMOTE và xây dựng luồng tự động ColumnTransformer</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-emerald-400 mb-2 uppercase tracking-wide">Kỹ Thuật Cân Bằng Dữ Liệu SMOTE</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      Sinh mẫu tổng hợp nằm trên đoạn thẳng nối mẫu thiểu số và láng giềng gần nhất. CHỈ áp dụng trên <code>X_train</code>, cấm áp dụng trên <code>X_test</code>!
    </p>
    <div class="p-2.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\mathbf{x}_{\text{new}} = \mathbf{x}_i + \lambda(\mathbf{x}_{zi} - \mathbf{x}_i) \quad (\lambda \in [0, 1])$$
    </div>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-cyan-400 mb-2 uppercase tracking-wide">ColumnTransformer Không Rò Rỉ</div>

```python {1-5}
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder

preprocessor = ColumnTransformer([
    ('num', StandardScaler(), ['age', 'bmi']),
    ('cat', OneHotEncoder(drop='first'), ['city'])
])
```

  </div>
</div>

<!-- Note: SMOTE balances minority classes in training set only. ColumnTransformer ensures leak-free processing pipelines. -->

---
layout: default
background: '#0b0f19'
---

# Mở Rộng: Xử Lý Ngôn Ngữ Tự Nhiên & Chuỗi Thời Gian
<div class="text-gray-400 mb-4">Ma trận TF-IDF, N-grams và nguyên tắc vàng CẤM xáo trộn (No Shuffle) trong Time Series</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">TF-IDF & Chọn Lọc Chi-Square (NLP)</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      TF-IDF phạt từ xuất hiện đại trà, tôn vinh từ khóa quý hiếm. N-grams (1, 2) bảo tồn ngữ cảnh phủ định.
    </p>
    <div class="p-2.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\text{TF-IDF} = TF(t, d) \times \log\left(\frac{|D|}{1 + |\{d \in D : t \in d\}|}\right)$$
    </div>
    <div class="mt-2 text-xs text-gray-400">
      Dùng <code>min_df=0.01</code> và Chi-Square để lọc bỏ 99% từ rác, tránh cạn RAM.
    </div>
  </div>

  <div class="card-glass p-4 border-l-4 border-amber-500">
    <div class="text-xs font-bold text-amber-400 mb-2 uppercase tracking-wide">Time Series: CẤM Xáo Trộn Dữ Liệu</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      Dữ liệu chuỗi thời gian vi phạm giả định $i.i.d$. Xáo trộn sẽ gây lỗi Look-ahead Bias (dùng dữ liệu tương lai đoán quá khứ).
    </p>
    <div class="p-2.5 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\text{Cov}(y_t, y_{t-k}) \ne 0 \quad (\text{Tự tương quan Autocorrelation})$$
    </div>
    <div class="mt-2 text-xs text-amber-300">
      Luôn cắt tập Train/Test theo đường thẳng thời gian tuyến tính!
    </div>
  </div>
</div>

<!-- Note: NLP TF-IDF weighting and strict temporal integrity in time series validation to prevent look-ahead bias. -->

---
layout: default
background: '#0b0f19'
---

# Thử Thách Phản Xạ: Module 09 Checkpoint
<div class="text-gray-400 mb-4">Kiểm tra khả năng nhận diện các thuật toán có hoặc không bị ảnh hưởng bởi phép chuẩn hóa</div>

<InteractiveQuiz
  question="Thuật toán nào dưới đây HOÀN TOÀN KHÔNG bị ảnh hưởng bởi việc bạn có chuẩn hóa (scale) dữ liệu hay không?"
  :options="['K-Nearest Neighbors (KNN)', 'Support Vector Machine (SVM)', 'Random Forest', 'Logistic Regression']"
  :answer="2"
  explanation="Chính xác! Cây quyết định và Rừng ngẫu nhiên chỉ so sánh thứ bậc các điểm chia (split points) nên hoàn toàn trơ lỳ trước các phép co giãn tỉ lệ."
  badge="Module 09 Checkpoint"
 />

<!-- Note: Verifying understanding of scale invariance in tree-based vs distance/gradient-based models. -->

---
layout: default
background: '#0b0f19'
---

# Module 10: Tối Ưu Hóa NumPy: Bộ Nhớ & SIMD
<div class="text-gray-400 mb-4">Bộ nhớ liền kề (Contiguous Buffer) vs Pointer Chasing và sức mạnh tính toán song song AVX</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4 border-l-4 border-rose-500">
    <div class="text-xs font-bold text-rose-400 uppercase mb-2">Nỗi Ám Ảnh Phân Mảnh Của Python List</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      Mỗi số nguyên Python là một PyObject 28-byte cồng kềnh. Python List chỉ chứa con trỏ trỏ lung tung trong RAM, khiến CPU liên tục bị Cache Miss!
    </p>
    <div class="p-2 bg-black/40 rounded text-xs font-mono text-rose-300">
      PyObject: 28 Bytes &bull; Cache Miss &bull; For-loop Overhead
    </div>
  </div>

  <div class="card-glass p-4 border-l-4 border-emerald-500">
    <div class="text-xs font-bold text-emerald-400 uppercase mb-2">Giải Pháp NumPy: Contiguous Buffer & SIMD</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-2">
      Dữ liệu nằm liền kề trong RAM. CPU nạp một phát trọn vẹn 64-byte Cache Line. Thanh ghi SIMD (AVX-512) tính toán song song 8-16 số cùng lúc!
    </p>
    <div class="p-2 bg-black/40 rounded text-xs font-mono text-emerald-300">
      int64: 8 Bytes &bull; 64-byte Cache Line &bull; SIMD 50x-100x
    </div>
  </div>
</div>

<div class="mt-4 p-3 bg-black/40 rounded-xl text-xs font-mono text-cyan-300 flex justify-between items-center">
  <span>Tốc độ thực nghiệm trên 10.000.000 phần tử:</span>
  <span class="text-emerald-400 font-bold">Python for-loop: 850ms &bull; NumPy Vectorized: 9ms (94x Faster)</span>
</div>

<!-- Note: NumPy memory contiguity and SIMD vectorization eliminating interpreter overhead and optimizing CPU cache line hits. -->

---
layout: default
background: '#0b0f19'
---

# Cơ Chế Lan Truyền (Broadcasting) & Bước Nhảy Stride = 0
<div class="text-gray-400 mb-1.5 text-xs">Trực quan hóa ma trận tương tác: Mở rộng chiều ảo tốn đúng 0 byte RAM bổ sung</div>

<BroadcastVisualizer />

<!-- Note: Interactive broadcast visualizer demonstrating rule checking and virtual stride=0 zero-copy memory expansion. -->

---
layout: default
background: '#0b0f19'
---

# Triển Khai Sản Phẩm REST API & Container Hóa Docker
<div class="text-gray-400 mb-2 text-xs">Đưa mô hình Machine Learning ra thế giới thực với FastAPI, Streamlit và Docker Image</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3">
    <div class="text-xs font-bold text-indigo-400 mb-1.5 uppercase tracking-wide">REST API Server Với FastAPI</div>

```python {1-5|6-10}
from fastapi import FastAPI
from pydantic import BaseModel
import pickle

app = FastAPI()
with open('model.pkl', 'rb') as f:
    model, scaler = pickle.load(f)

@app.post('/predict')
def predict(features: list[float]):
    scaled = scaler.transform([features])
    return {'pred': int(model.predict(scaled)[0])}
```

  </div>

  <div class="card-glass p-3">
    <div class="text-xs font-bold text-cyan-400 mb-1.5 uppercase tracking-wide">Dockerfile Chuẩn Sản Xuất</div>

```dockerfile {1-4|5-7}
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000"]
```

    <div class="mt-1.5 text-xs text-gray-400">
      Đóng gói toàn bộ runtime, thư viện và mã nguồn giúp loại bỏ hoàn toàn lỗi lệch môi trường.
    </div>
  </div>
</div>

<!-- Note: Packaging trained models into high-performance FastAPI microservices wrapped in lightweight Docker containers. -->

---
layout: default
background: '#0b0f19'
---

# Tổng Kết Đỉnh Cao: Đánh Đổi Bias vs Variance
<div class="text-gray-400 mb-4">Bản chất của sai số tổng quát và triết lý tối thượng của Nhà Khoa học Dữ liệu trưởng</div>

<div class="grid grid-cols-2 gap-5">
  <div class="card-glass p-4">
    <div class="text-xs font-bold text-indigo-400 mb-2 uppercase tracking-wide">Phân Rã Sai Số Tổng Quát (Error Decomposition)</div>
    <p class="text-xs text-gray-300 leading-relaxed mb-3">
      Mục tiêu của Machine Learning là tìm điểm cân bằng ngọt ngào (Sweet Spot) giữa Bias và Variance:
    </p>
    <div class="p-3 bg-black/40 rounded text-xs font-mono text-cyan-300">
      $$\text{Total Error} = \text{Bias}^2 + \text{Variance} + \sigma_\epsilon^2$$
    </div>
    <ul class="mt-2 text-xs text-gray-300 space-y-1">
      <li>• <b>High Bias (Underfitting):</b> Mô hình quá ngây thơ $\to$ Tăng độ phức tạp.</li>
      <li>• <b>High Variance (Overfitting):</b> Học vẹt cả nhiễu $\to$ Regularization, Bagging.</li>
    </ul>
  </div>

  <div class="card-glass p-4">
    <div class="text-xs font-bold text-emerald-400 mb-2 uppercase tracking-wide">Tiêu Chí Chọn Mô Hình Thực Chiến</div>
    <ul class="text-xs text-gray-300 space-y-2 mb-3">
      <li>• <b>Dữ liệu bảng $\le 10.000$ dòng:</b> Logistic/Linear Regression, Random Forest.</li>
      <li>• <b>Dữ liệu bảng hàng triệu dòng:</b> LightGBM, XGBoost, CatBoost.</li>
      <li>• <b>Dữ liệu phi cấu trúc (Ảnh, Text):</b> Deep Learning, CNN, Transformers.</li>
    </ul>
    <div class="p-3 bg-indigo-950/40 border border-indigo-500/30 rounded-lg text-xs text-indigo-200">
      <b>Triết lý Master:</b> Một Data Scientist giỏi không phải là người luôn dùng mô hình phức tạp nhất, mà là người biết chọn mô hình ĐƠN GIẢN NHẤT giải quyết trọn vẹn bài toán kinh doanh!
    </div>
  </div>
</div>

<!-- Note: Ultimate takeaway: bias-variance trade-off governs all statistical learning. Simplicity and explainability trump raw complexity. -->

---
layout: default
background: '#0b0f19'
---

# Thử Thách Phản Xạ: Module 10 Checkpoint
<div class="text-gray-400 mb-4">Kiểm tra hiểu biết về vai trò của công nghệ ảo hóa Docker trong triển khai hệ thống MLOps</div>

<InteractiveQuiz
  question="Trong kiến trúc triển khai mô hình Machine Learning chuẩn sản xuất, vai trò cốt lõi của Docker là gì?"
  :options="['Đóng gói toàn bộ mã nguồn, thư viện và môi trường vào container độc lập để chạy nhất quán trên mọi máy chủ', 'Tự động làm tăng độ chính xác của mô hình lên 10%', 'Điền tự động các giá trị thiếu trong dữ liệu', 'Thay thế hoàn toàn ngôn ngữ lập trình Python']"
  :answer="0"
  explanation="Chính xác! Docker giải quyết triệt để bài toán môi trường triển khai, đảm bảo code chạy trên máy phát triển giống hệt trên máy chủ đám mây production."
  badge="Module 10 Checkpoint"
 />

<!-- Note: Containerization enables reproducible deployment pipelines and guarantees consistency across environments. -->

---
layout: cover
background: '#0b0f19'
class: text-center
---

# Chúc Mừng Bạn Đã Hoàn Thành Khóa Học!
<div class="text-xl text-emerald-400 font-semibold mb-4">Chứng Chỉ Tốt Nghiệp AI & Data Science Mastery</div>
<div class="text-sm text-gray-400 max-w-xl mx-auto mb-8">
  Bạn đã xuất sắc làm chủ toàn bộ 10 Module kiến thức: từ nền tảng toán học, giải thuật học máy kinh điển đến kiến trúc Deep Learning và tối ưu hóa hệ thống hiệu năng cao.
</div>

<div class="flex justify-center gap-2.5 flex-wrap max-w-2xl mx-auto">
  <span class="badge-indigo">[M01] Khởi Đầu Nan</span>
  <span class="badge-cyan">[M02] Xạ Thủ Đo Lường</span>
  <span class="badge-emerald">[M03] Bậc Thầy Làm Sạch</span>
  <span class="badge-amber">[M04] Kiếm Sĩ Tuyến Tính</span>
  <span class="badge-indigo">[M05] Thần Rừng Quyết Định</span>
  <span class="badge-cyan">[M06] Bậc Thầy Pipeline</span>
  <span class="badge-emerald">[M07] Pháp Sư Ngôn Ngữ</span>
  <span class="badge-amber">[M08] Du Hành Thời Gian</span>
  <span class="badge-indigo">[M09] Đạo Diễn Gợi Ý</span>
  <span class="badge-emerald">[M10] Kiến Trúc Sư Trưởng</span>
</div>

<div class="mt-8 text-xs font-mono text-gray-500">
  Slidev Engine &bull; Deep Tech Presentation System &bull; 60 FPS Fluid Interactions
</div>

<!-- Note: Congratulations on mastering the entire AI & Data Science curriculum. Ready for production engineering and real-world impact. -->
