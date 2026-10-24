<script setup lang="ts">
import { ref, computed, watch } from 'vue'

const props = withDefaults(
  defineProps<{
    unitPrice?: number
    unitCost?: number
  }>(),
  {
    unitPrice: 5.0,
    unitCost: 2.5
  }
)

const emit = defineEmits<{
  (e: 'change:stock', stock: number): void
  (e: 'simulate', result: {
    stock: number
    demand: number
    sold: number
    stockout: number
    waste: number
    revenue: number
    cost: number
    profit: number
    lostProfit: number
  }): void
}>()

// State
const stock = ref(50)
const demand = ref(75)

// Presets for demand scenarios
const scenarios = [
  { label: 'Trời Mưa (Thấp)', demand: 30, desc: 'Thời tiết xấu, ít khách vãng lai' },
  { label: 'Ngày Thường (Vừa)', demand: 65, desc: 'Lượng khách trung bình ổn định' },
  { label: 'Lễ Hội / Cuối Tuần (Cao)', demand: 95, desc: 'Nhu cầu bùng nổ xung quanh xe' }
]

function applyScenario(sc: typeof scenarios[0]) {
  demand.value = sc.demand
}

// Economic computations
const metrics = computed(() => {
  const q = stock.value
  const d = demand.value
  const p = props.unitPrice
  const c = props.unitCost
  const marginPerUnit = p - c

  const sold = Math.min(q, d)
  const stockout = Math.max(0, d - q) // Dark data (unrecorded demand)
  const waste = Math.max(0, q - d)

  const revenue = sold * p
  const cost = q * c
  const profit = revenue - cost
  const lostProfit = stockout * marginPerUnit // Opportunity cost
  const wasteCost = waste * c

  return {
    stock: q,
    demand: d,
    sold,
    stockout,
    waste,
    revenue,
    cost,
    profit,
    lostProfit,
    wasteCost,
    sellThroughRate: q > 0 ? Math.round((sold / q) * 100) : 0,
    demandSatisfactionRate: d > 0 ? Math.round((sold / d) * 100) : 0
  }
})

function onStockChange(val: number) {
  stock.value = val
  emit('change:stock', val)
}

watch(
  [stock, demand, () => props.unitPrice, () => props.unitCost],
  () => {
    emit('simulate', {
      stock: stock.value,
      demand: demand.value,
      sold: metrics.value.sold,
      stockout: metrics.value.stockout,
      waste: metrics.value.waste,
      revenue: metrics.value.revenue,
      cost: metrics.value.cost,
      profit: metrics.value.profit,
      lostProfit: metrics.value.lostProfit
    })
  },
  { immediate: true }
)
</script>

<template>
  <div class="food-truck-simulator w-full rounded-xl bg-[#111827]/80 backdrop-blur-md border border-white/10 p-3 shadow-xl text-slate-100 font-sans my-2 select-none">
    <!-- Header -->
    <div class="flex flex-wrap items-center justify-between gap-2 pb-2 border-b border-white/10">
      <div class="flex items-center gap-2.5">
        <div class="w-7 h-7 rounded-lg bg-gradient-to-tr from-amber-500 to-rose-500 flex items-center justify-center font-bold text-white shadow-md shadow-amber-500/20 text-xs">
          POS
        </div>
        <div>
          <h3 class="text-sm font-display font-bold text-white flex items-center gap-2">
            Mô Phỏng Kinh Tế Dark Data (Food Truck Simulator)
            <span class="text-[10px] px-2 py-0.5 rounded-full font-semibold bg-rose-500/20 text-rose-300 border border-rose-500/30">
              Chi Phí Cơ Hội Vô Hình
            </span>
          </h3>
          <p class="text-[11px] text-slate-400 leading-tight">
            Minh hoạ tại sao máy POS không bao giờ ghi lại được nhu cầu của khách hàng bỏ về khi hết hàng
          </p>
        </div>
      </div>

      <!-- Price params badge -->
      <div class="flex items-center gap-2 text-[11px]">
        <span class="px-2 py-0.5 rounded bg-white/5 border border-white/10 text-slate-300 font-mono">
          Giá bán: <strong class="text-emerald-400">${{ unitPrice.toFixed(2) }}</strong>
        </span>
        <span class="px-2 py-0.5 rounded bg-white/5 border border-white/10 text-slate-300 font-mono">
          Giá vốn: <strong class="text-amber-400">${{ unitCost.toFixed(2) }}</strong>
        </span>
      </div>
    </div>

    <!-- Sliders and Scenarios -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-2.5 my-2">
      <!-- Stock Input Slider -->
      <div class="bg-[#141c2e]/60 p-2.5 rounded-lg border border-indigo-500/30 flex flex-col justify-between">
        <div class="flex items-center justify-between text-xs mb-1">
          <span class="font-semibold text-slate-200 flex items-center gap-1.5">
            <span class="w-2 h-2 rounded-full bg-indigo-500 inline-block"></span>
            Sản Lượng Chuẩn Bị (Q Stock):
          </span>
          <span class="font-mono font-bold text-indigo-300 bg-indigo-950/60 px-2 py-0.5 rounded border border-indigo-700/50 text-[11px]">
            {{ stock }} phần
          </span>
        </div>
        <input
          type="range"
          :value="stock"
          min="0"
          max="100"
          step="1"
          @input="onStockChange(parseInt(($event.target as HTMLInputElement).value))"
          class="w-full accent-indigo-500 cursor-pointer h-1 bg-slate-700 rounded-lg appearance-none my-1"
        />
        <div class="flex justify-between text-[10px] text-slate-500 font-mono mt-0.5">
          <span>0 phần (Đóng cửa)</span>
          <span>50 phần</span>
          <span>100 phần (Tối đa)</span>
        </div>
      </div>

      <!-- Demand Slider & Scenarios -->
      <div class="bg-[#141c2e]/60 p-2.5 rounded-lg border border-amber-500/30 flex flex-col justify-between">
        <div class="flex items-center justify-between text-xs mb-1">
          <span class="font-semibold text-slate-200 flex items-center gap-1.5">
            <span class="w-2 h-2 rounded-full bg-amber-500 inline-block"></span>
            Nhu Cầu Khách Thực Tế (D True Demand):
          </span>
          <span class="font-mono font-bold text-amber-300 bg-amber-950/60 px-2 py-0.5 rounded border border-amber-700/50 text-[11px]">
            {{ demand }} khách
          </span>
        </div>
        <input
          type="range"
          v-model.number="demand"
          min="0"
          max="100"
          step="1"
          class="w-full accent-amber-500 cursor-pointer h-1 bg-slate-700 rounded-lg appearance-none my-1"
        />
        <div class="flex items-center gap-1.5 mt-1">
          <button
            v-for="(sc, i) in scenarios"
            :key="i"
            @click="applyScenario(sc)"
            :class="[
              'px-2 py-0.5 rounded text-[10px] transition-all border cursor-pointer',
              demand === sc.demand
                ? 'bg-amber-600/30 text-amber-200 border-amber-500/50'
                : 'bg-white/5 text-slate-400 border-white/10 hover:text-slate-200 hover:border-white/20'
            ]"
            :title="sc.desc"
          >
            {{ sc.label }}
          </button>
        </div>
      </div>
    </div>

    <!-- Visual Inventory Demand Bar -->
    <div class="bg-[#111728]/60 p-2 rounded-lg border border-white/10 my-2">
      <div class="flex items-center justify-between text-[10px] text-slate-400 mb-1">
        <span class="font-medium text-slate-300">Phân Phối Khách Hàng & Hàng Hoá</span>
        <div class="flex items-center gap-2.5 font-mono text-[10px]">
          <span class="flex items-center gap-1"><span class="w-1.5 h-1.5 rounded-full bg-emerald-500"></span> Đã Bán: {{ metrics.sold }}</span>
          <span v-if="metrics.stockout > 0" class="flex items-center gap-1 text-rose-400">
            <span class="w-1.5 h-1.5 rounded-full bg-rose-500 animate-pulse"></span> Dark Data: {{ metrics.stockout }}
          </span>
          <span v-if="metrics.waste > 0" class="flex items-center gap-1 text-slate-400">
            <span class="w-1.5 h-1.5 rounded-full bg-slate-600"></span> Thừa: {{ metrics.waste }}
          </span>
        </div>
      </div>

      <div class="h-2.5 w-full bg-slate-800 rounded-full overflow-hidden flex shadow-inner">
        <!-- Sold portion -->
        <div
          class="bg-emerald-500 h-full transition-all duration-300"
          :style="{ width: `${Math.min(100, (metrics.sold / Math.max(1, Math.max(stock, demand))) * 100)}%` }"
        ></div>
        <!-- Waste portion -->
        <div
          v-if="metrics.waste > 0"
          class="bg-slate-600 h-full transition-all duration-300"
          :style="{ width: `${(metrics.waste / Math.max(1, Math.max(stock, demand))) * 100}%` }"
        ></div>
        <!-- Stockout (Dark data) portion -->
        <div
          v-if="metrics.stockout > 0"
          class="bg-rose-500/80 h-full transition-all duration-300 repeating-stripes"
          :style="{ width: `${(metrics.stockout / Math.max(1, Math.max(stock, demand))) * 100}%` }"
        ></div>
      </div>
    </div>

    <!-- Reactive Real-Time Metrics Grid -->
    <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2 my-2">
      <!-- Sold Units -->
      <div class="bg-[#141c2e]/60 p-2 rounded-lg border border-emerald-500/30">
        <div class="text-[10px] text-slate-400 uppercase font-semibold">Đã Bán (POS)</div>
        <div class="text-sm font-bold font-mono text-emerald-400 mt-0.5">
          {{ metrics.sold }} <span class="text-[10px] font-normal text-slate-400">phần</span>
        </div>
        <div class="text-[9px] text-slate-500 mt-0.5 font-mono">
          Tỉ lệ bán: {{ metrics.sellThroughRate }}%
        </div>
      </div>

      <!-- Lost Demand (Dark Data) -->
      <div class="bg-[#141c2e]/60 p-2 rounded-lg border border-rose-500/40 bg-gradient-to-b from-[#141c2e]/60 to-rose-950/20">
        <div class="text-[10px] text-rose-300 uppercase font-semibold flex items-center gap-1">
          <span>Dark Data</span>
          <span class="w-1.5 h-1.5 rounded-full bg-rose-500 animate-pulse"></span>
        </div>
        <div class="text-sm font-bold font-mono text-rose-400 mt-0.5">
          {{ metrics.stockout }} <span class="text-[10px] font-normal text-rose-300/80">khách</span>
        </div>
        <div class="text-[9px] text-rose-400/80 mt-0.5 font-mono">
          POS ghi nhận: 0
        </div>
      </div>

      <!-- Gross Revenue -->
      <div class="bg-[#141c2e]/60 p-2 rounded-lg border border-cyan-500/30">
        <div class="text-[10px] text-slate-400 uppercase font-semibold">Doanh Thu</div>
        <div class="text-sm font-bold font-mono text-cyan-300 mt-0.5">
          ${{ metrics.revenue.toFixed(1) }}
        </div>
        <div class="text-[9px] text-slate-500 mt-0.5 font-mono">
          ${{ unitPrice }} &times; {{ metrics.sold }}
        </div>
      </div>

      <!-- Food Production Cost -->
      <div class="bg-[#141c2e]/60 p-2 rounded-lg border border-white/10">
        <div class="text-[10px] text-slate-400 uppercase font-semibold">Chi Phí Vốn</div>
        <div class="text-sm font-bold font-mono text-slate-300 mt-0.5">
          ${{ metrics.cost.toFixed(1) }}
        </div>
        <div class="text-[9px] text-slate-500 mt-0.5 font-mono">
          ${{ unitCost }} &times; {{ stock }}
        </div>
      </div>

      <!-- Realized Net Profit -->
      <div :class="[
        'p-2 rounded-lg border transition-all',
        metrics.profit >= 0
          ? 'bg-[#141c2e]/60 border-emerald-500/40 text-emerald-300'
          : 'bg-[#141c2e]/60 border-rose-500/40 text-rose-300'
      ]">
        <div class="text-[10px] text-slate-400 uppercase font-semibold">Lợi Nhuận</div>
        <div class="text-sm font-bold font-mono mt-0.5">
          {{ metrics.profit >= 0 ? '+' : '' }}${{ metrics.profit.toFixed(1) }}
        </div>
        <div class="text-[9px] text-slate-400 mt-0.5 font-mono">
          Doanh thu - Vốn
        </div>
      </div>

      <!-- Opportunity Cost (Lost Profit) -->
      <div class="bg-[#141c2e]/60 p-2 rounded-lg border border-amber-500/40 bg-gradient-to-b from-[#141c2e]/60 to-amber-950/20">
        <div class="text-[10px] text-amber-300 uppercase font-semibold">Bỏ Lỡ</div>
        <div class="text-sm font-bold font-mono text-amber-400 mt-0.5">
          -${{ metrics.lostProfit.toFixed(1) }}
        </div>
        <div class="text-[9px] text-amber-400/80 mt-0.5 font-mono">
          Chi phí cơ hội
        </div>
      </div>
    </div>

    <!-- Dark Data Explanation Card -->
    <div class="mt-2 p-2.5 rounded-lg bg-[#111728]/60 border border-rose-500/30 flex items-start gap-2.5 text-xs leading-snug">
      <div class="shrink-0 mt-0.5">
        <span class="px-1.5 py-0.5 rounded text-[10px] font-bold bg-rose-500/20 text-rose-300 border border-rose-500/40 uppercase tracking-wider font-mono">[CẢNH BÁO]</span>
      </div>
      <div>
        <div class="font-bold font-display text-rose-300 text-xs mb-0.5 flex items-center gap-2">
          Bẫy Dữ Liệu Vô Hình (Dark Data Trap trong AI & Kinh Doanh)
        </div>
        <p class="text-slate-300 text-[11px]">
          Khi chuẩn bị <strong class="text-white font-mono">{{ stock }}</strong> phần nhưng có <strong class="text-white font-mono">{{ demand }}</strong> khách muốn mua: máy POS chỉ ghi nhận đã bán được <strong class="text-emerald-400 font-mono">{{ metrics.sold }}</strong> phần với tỷ lệ bán hết 100%. Nếu kỹ sư AI huấn luyện mô hình dự báo chỉ dựa trên dữ liệu POS lịch sử, AI sẽ kết luận sai lầm rằng <span class="italic text-rose-300">"nhu cầu tối đa của thị trường chỉ là {{ metrics.sold }} phần"</span>, bỏ sót hoàn toàn <strong class="text-rose-400 font-mono">{{ metrics.stockout }}</strong> khách tiềm năng và đánh mất <strong class="text-amber-400 font-mono">${{ metrics.lostProfit.toFixed(1) }}</strong> lợi nhuận!
        </p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.repeating-stripes {
  background-image: repeating-linear-gradient(
    45deg,
    rgba(244, 63, 94, 0.7),
    rgba(244, 63, 94, 0.7) 6px,
    rgba(225, 29, 72, 0.9) 6px,
    rgba(225, 29, 72, 0.9) 12px
  );
}

.food-truck-simulator input[type="range"]::-webkit-slider-thumb {
  -webkit-appearance: none;
  height: 12px;
  width: 12px;
  border-radius: 50%;
  background: #ffffff;
  cursor: pointer;
  box-shadow: 0 0 6px rgba(255, 255, 255, 0.5);
}
</style>
