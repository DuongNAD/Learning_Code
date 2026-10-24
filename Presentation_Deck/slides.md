---
theme: default
background: '#0b0f19'
title: Master Presentation Hub — Deep Tech Slidev
info: |
  ## Unified Presentation Hub
  Consolidating GCI World 2026 and AI/ML Mastery Curriculum.
class: text-center
highlighter: shiki
lineNumbers: true
drawings:
  persist: false
transition: slide-left
css: unocss
mdc: true
fonts:
  sans: 'Plus Jakarta Sans'
  display: 'Be Vietnam Pro'
  mono: 'JetBrains Mono'
  weights: '300,400,500,600,700,800'
  italic: false
  fallbacks:
    - 'system-ui'
    - '-apple-system'
    - 'sans-serif'
---

# Deep Tech Presentation Hub
<div class="text-lg gradient-text-indigo-cyan font-semibold mb-2">
  Unified Interactive Slide System
</div>
<div class="text-xs text-gray-400 max-w-xl mx-auto mb-3">
  Hệ thống trình chiếu bài giảng tương tác cao cấp kết hợp GCI World 2026 và 10 Module AI & ML Mastery trên nền tảng Slidev, Vue 3, Vite & UnoCSS.
</div>

<div class="grid grid-cols-3 gap-4 max-w-4xl mx-auto text-left">
  <div class="card-glass p-3.5 hover:border-indigo-500/60 transition-all cursor-pointer">
    <div class="text-[11px] font-mono text-indigo-400 mb-0.5">DECK 01</div>
    <div class="text-base font-bold text-white mb-1.5">GCI Buổi 0</div>
    <div class="text-[11px] text-gray-400 leading-snug">
      Khoá học tiền trạm: Thống kê, xác suất, thuật toán và minh chứng đại số tuyến tính chuẩn Matsuo Lab.
    </div>
    <div class="mt-2.5 flex items-center justify-between">
      <span class="badge-indigo text-[10px]">Preparatory</span>
      <span class="text-[11px] text-indigo-300 font-mono">Slide 3 &rarr;</span>
    </div>
  </div>

  <div class="card-glass p-3.5 hover:border-cyan-500/60 transition-all cursor-pointer">
    <div class="text-[11px] font-mono text-cyan-400 mb-0.5">DECK 02</div>
    <div class="text-base font-bold text-white mb-1.5">GCI Buổi 1</div>
    <div class="text-[11px] text-gray-400 leading-snug">
      Định hướng & tư duy định lượng: 7-Eleven Tanpin Kanri, Data Flywheel & mô phỏng Dark Data.
    </div>
    <div class="mt-2.5 flex items-center justify-between">
      <span class="badge-cyan text-[10px]">Orientation</span>
      <span class="text-[11px] text-cyan-300 font-mono">Slide 6 &rarr;</span>
    </div>
  </div>

  <div class="card-glass p-3.5 hover:border-emerald-500/60 transition-all cursor-pointer">
    <div class="text-[11px] font-mono text-emerald-400 mb-0.5">DECK 03</div>
    <div class="text-base font-bold text-white mb-1.5">AI & ML Mastery</div>
    <div class="text-[11px] text-gray-400 leading-snug">
      10 Module toàn diện: Hồi quy, Cây quyết định, Deep Learning, Tối ưu hóa NumPy và MLOps.
    </div>
    <div class="mt-2.5 flex items-center justify-between">
      <span class="badge-emerald text-[10px]">10 Modules</span>
      <span class="text-[11px] text-emerald-300 font-mono">Slide 9 &rarr;</span>
    </div>
  </div>
</div>

---
layout: default
---

# Hướng Dẫn Điều Khiển & Phím Tắt Trình Chiếu
<div class="text-gray-400 mb-2 text-xs">Tận dụng tối đa các công cụ tương tác tích hợp sẵn trong Slidev</div>

<div class="grid grid-cols-2 gap-4">
  <div class="card-glass p-3.5">
    <div class="text-sm font-bold text-indigo-400 mb-2 flex items-center gap-2">
      <span class="px-2 py-0.5 rounded bg-indigo-500/20 text-[10px] font-mono">Phím Tắt</span>
      <span>Điều Hướng Cơ Bản</span>
    </div>
    <div class="space-y-1 text-xs">
      <div class="flex justify-between items-center py-1 border-b border-gray-800">
        <span class="text-gray-300">Chuyển tiếp slide / Hiệu ứng tiếp theo</span>
        <kbd class="px-1.5 py-0.5 bg-gray-800 border border-gray-700 rounded text-[11px] font-mono text-cyan-300">Space / &rarr;</kbd>
      </div>
      <div class="flex justify-between items-center py-1 border-b border-gray-800">
        <span class="text-gray-300">Quay lại slide trước</span>
        <kbd class="px-1.5 py-0.5 bg-gray-800 border border-gray-700 rounded text-[11px] font-mono text-cyan-300">&larr;</kbd>
      </div>
      <div class="flex justify-between items-center py-1 border-b border-gray-800">
        <span class="text-gray-300">Chế độ toàn màn hình (Fullscreen)</span>
        <kbd class="px-1.5 py-0.5 bg-gray-800 border border-gray-700 rounded text-[11px] font-mono text-cyan-300">F</kbd>
      </div>
      <div class="flex justify-between items-center py-1">
        <span class="text-gray-300">Chế độ Tổng quan Lưới (Overview Grid)</span>
        <kbd class="px-1.5 py-0.5 bg-gray-800 border border-gray-700 rounded text-[11px] font-mono text-cyan-300">O</kbd>
      </div>
    </div>
  </div>

  <div class="card-glass p-3.5">
    <div class="text-sm font-bold text-cyan-400 mb-2 flex items-center gap-2">
      <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-[10px] font-mono">Chuyên Nghiệp</span>
      <span>Công Cụ Trình Giảng & Tương Tác</span>
    </div>
    <div class="space-y-2 text-xs text-gray-300">
      <div class="p-2 bg-black/40 rounded-lg border border-cyan-500/20">
        <div class="font-bold text-cyan-300 mb-0.5 flex items-center gap-2">
          <span>Chế độ Người Thuyết Trình (Presenter View)</span>
        </div>
        <p class="text-[11px] text-gray-400 leading-snug">
          Truy cập <code>/presenter</code> để mở giao diện 2 màn hình đồng bộ thời gian thực: ghi chú giảng viên (Speaker Notes), hẹn giờ và xem trước slide tiếp theo.
        </p>
      </div>
      <div class="p-2 bg-black/40 rounded-lg border border-emerald-500/20">
        <div class="font-bold text-emerald-300 mb-0.5 flex items-center gap-2">
          <span>Công Cụ Vẽ & Chú Thích Trực Tiếp (Drawing Toolbar)</span>
        </div>
        <p class="text-[11px] text-gray-400 leading-snug">
          Sử dụng thanh công cụ vẽ ở góc dưới bên trái để đánh dấu, vẽ sơ đồ và khoanh vùng nội dung quan trọng ngay trong bài giảng.
        </p>
      </div>
    </div>
  </div>
</div>

---
src: ./decks/01_gci_buoi0.md
---

---
src: ./decks/02_gci_buoi1.md
---

---
src: ./decks/03_aiml_mastery.md
---
