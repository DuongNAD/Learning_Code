<script setup lang="ts">
import { ref, computed, watch } from 'vue'

const props = withDefaults(
  defineProps<{
    initialShapeA?: number[]
    initialShapeB?: number[]
  }>(),
  {
    initialShapeA: () => [3, 1],
    initialShapeB: () => [1, 4]
  }
)

const emit = defineEmits<{
  (e: 'update:shape', payload: { shapeA: number[]; shapeB: number[]; outputShape: number[] }): void
  (e: 'step', currentStep: number): void
  (e: 'reset'): void
}>()

// Reactive shapes
const shapeA = ref<[number, number]>([props.initialShapeA[0] ?? 3, props.initialShapeA[1] ?? 1])
const shapeB = ref<[number, number]>([props.initialShapeB[0] ?? 1, props.initialShapeB[1] ?? 4])

// Expansion view mode
const isExpandedView = ref(true)
const currentStep = ref(1)

// Sample matrix values
const rawDataA = [
  [10, 20, 30, 40],
  [50, 60, 70, 80],
  [90, 100, 110, 120],
  [130, 140, 150, 160]
]

const rawDataB = [
  [1, 2, 3, 4],
  [5, 6, 7, 8],
  [9, 10, 11, 12],
  [13, 14, 15, 16]
]

// Check compatibility and calculate output shape
const broadcastResult = computed(() => {
  const [rA, cA] = shapeA.value
  const [rB, cB] = shapeB.value

  const rCompatible = rA === rB || rA === 1 || rB === 1
  const cCompatible = cA === cB || cA === 1 || cB === 1

  const isCompatible = rCompatible && cCompatible
  const outRows = isCompatible ? Math.max(rA, rB) : 0
  const outCols = isCompatible ? Math.max(cA, cB) : 0

  return {
    isCompatible,
    outRows,
    outCols,
    aExpandsRows: rA === 1 && outRows > 1,
    aExpandsCols: cA === 1 && outCols > 1,
    bExpandsRows: rB === 1 && outRows > 1,
    bExpandsCols: cB === 1 && outCols > 1,
  }
})

// Memory savings computation (float64 = 8 bytes)
const memoryStats = computed(() => {
  const { isCompatible, outRows, outCols } = broadcastResult.value
  if (!isCompatible) return { originalBytes: 0, naiveBytes: 0, savedBytes: 0, savedPercent: 0 }

  const [rA, cA] = shapeA.value
  const [rB, cB] = shapeB.value

  const originalElements = (rA * cA) + (rB * cB)
  const originalBytes = originalElements * 8

  // If we naively copied the arrays to full expanded shape before adding:
  const naiveElements = (outRows * outCols * 2)
  const naiveBytes = naiveElements * 8

  // NumPy allocates 0 additional bytes for operand expansion!
  const savedBytes = Math.max(0, naiveBytes - originalBytes)
  const savedPercent = naiveBytes > 0 ? Math.round((savedBytes / naiveBytes) * 100) : 0

  return {
    originalBytes,
    naiveBytes,
    savedBytes,
    savedPercent
  }
})

// Presets
const presets = [
  { label: '[3, 1] + [1, 4]', a: [3, 1] as [number, number], b: [1, 4] as [number, number], desc: 'Vector hàng + Vector cột (Outer Grid)' },
  { label: '[3, 3] + [1, 3]', a: [3, 3] as [number, number], b: [1, 3] as [number, number], desc: 'Cộng Bias vào từng hàng (Row-wise Bias)' },
  { label: '[4, 1] + [1, 3]', a: [4, 1] as [number, number], b: [1, 3] as [number, number], desc: 'Lưới toạ độ 2D (Meshgrid 4x3)' },
  { label: '[2, 3] + [1, 3]', a: [2, 3] as [number, number], b: [1, 3] as [number, number], desc: 'Chuẩn hoá Mini-batch 2 mẫu' }
]

function applyPreset(p: typeof presets[0]) {
  shapeA.value = [...p.a]
  shapeB.value = [...p.b]
  currentStep.value = 1
  emitChange()
}

function setStep(step: number) {
  currentStep.value = step
  if (step >= 3) {
    isExpandedView.value = true
  } else if (step === 1) {
    isExpandedView.value = false
  }
  emit('step', step)
}

function nextStep() {
  if (currentStep.value < 5) {
    setStep(currentStep.value + 1)
  }
}

function prevStep() {
  if (currentStep.value > 1) {
    setStep(currentStep.value - 1)
  }
}

function reset() {
  shapeA.value = [props.initialShapeA[0] ?? 3, props.initialShapeA[1] ?? 1]
  shapeB.value = [props.initialShapeB[0] ?? 1, props.initialShapeB[1] ?? 4]
  currentStep.value = 1
  isExpandedView.value = true
  emit('reset')
  emitChange()
}

function emitChange() {
  const { outRows, outCols } = broadcastResult.value
  emit('update:shape', {
    shapeA: [...shapeA.value],
    shapeB: [...shapeB.value],
    outputShape: [outRows, outCols]
  })
}

// Watchers for reactivity
watch([shapeA, shapeB], () => {
  emitChange()
}, { deep: true })

// Helper to get element value
function getValA(r: number, c: number): number {
  const [rA, cA] = shapeA.value
  const actualR = rA === 1 ? 0 : r
  const actualC = cA === 1 ? 0 : c
  return rawDataA[actualR % 4][actualC % 4]
}

function getValB(r: number, c: number): number {
  const [rB, cB] = shapeB.value
  const actualR = rB === 1 ? 0 : r
  const actualC = cB === 1 ? 0 : c
  return rawDataB[actualR % 4][actualC % 4]
}

function isVirtualA(r: number, c: number): boolean {
  const [rA, cA] = shapeA.value
  return (rA === 1 && r > 0) || (cA === 1 && c > 0)
}

function isVirtualB(r: number, c: number): boolean {
  const [rB, cB] = shapeB.value
  return (rB === 1 && r > 0) || (cB === 1 && c > 0)
}
</script>

<template>
  <div class="broadcast-visualizer w-full rounded-xl bg-[#111827]/80 backdrop-blur-md border border-white/10 p-3 sm:p-4 shadow-xl text-slate-100 font-sans my-2 select-none">
    <!-- Header with controls -->
    <div class="flex flex-wrap items-center justify-between gap-2 pb-2.5 border-b border-white/10">
      <div class="flex items-center gap-2.5">
        <div class="w-7 h-7 rounded-lg bg-gradient-to-tr from-indigo-500 to-cyan-400 flex items-center justify-center font-bold text-white shadow-md shadow-indigo-500/20 text-xs">
          NumPy
        </div>
        <div>
          <h3 class="text-sm font-display font-bold text-white flex items-center gap-2">
            Broadcasting Stride = 0 Visualizer
            <span class="text-[10px] px-2 py-0.5 rounded-full font-semibold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
              0-Byte RAM Copy
            </span>
          </h3>
          <p class="text-[11px] text-slate-400 leading-tight">
            Cơ chế căn chỉnh chiều ảo và bước nhảy con trỏ Stride=0 trong bộ nhớ C-Contiguous
          </p>
        </div>
      </div>

      <!-- Presets & Reset -->
      <div class="flex items-center gap-2">
        <div class="flex items-center bg-white/5 p-0.5 rounded-lg border border-white/10 text-xs">
          <button
            v-for="(p, i) in presets"
            :key="i"
            @click="applyPreset(p)"
            :class="[
              'px-2 py-0.5 rounded transition-all text-xs font-mono font-medium cursor-pointer',
              shapeA[0] === p.a[0] && shapeA[1] === p.a[1] && shapeB[0] === p.b[0] && shapeB[1] === p.b[1]
                ? 'bg-indigo-600 text-white shadow'
                : 'text-slate-400 hover:text-slate-200'
            ]"
            :title="p.desc"
          >
            {{ p.label }}
          </button>
        </div>

        <button
          @click="reset"
          class="px-2 py-1 rounded-lg border border-white/10 bg-white/5 hover:bg-white/10 text-xs text-slate-300 transition-colors cursor-pointer"
          title="Reset to default shapes"
        >
          Reset
        </button>
      </div>
    </div>

    <!-- Dimension Controls & Stride Info Banner -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-2.5 my-2.5">
      <!-- Shape A Box -->
      <div class="bg-[#141b2d]/60 backdrop-blur-sm p-2.5 rounded-xl border border-indigo-500/30 flex flex-col justify-between">
        <div class="flex items-center justify-between mb-1.5">
          <span class="text-xs font-bold text-indigo-400 uppercase tracking-wider flex items-center gap-1.5">
            <span class="w-2 h-2 rounded-full bg-indigo-500 inline-block"></span>
            Ma trận A: Shape [{{ shapeA[0] }}, {{ shapeA[1] }}]
          </span>
          <span class="text-[10px] font-mono text-slate-400">
            {{ shapeA[0] * shapeA[1] }} phần tử ({{ shapeA[0] * shapeA[1] * 8 }}B)
          </span>
        </div>
        <div class="flex items-center gap-2.5">
          <label class="text-xs text-slate-400 flex items-center gap-1">
            Hàng:
            <select
              v-model.number="shapeA[0]"
              class="bg-white/10 text-white text-xs rounded px-1.5 py-0.5 border border-white/10 focus:border-indigo-400 outline-none"
            >
              <option :value="1">1</option>
              <option :value="2">2</option>
              <option :value="3">3</option>
              <option :value="4">4</option>
            </select>
          </label>
          <label class="text-xs text-slate-400 flex items-center gap-1">
            Cột:
            <select
              v-model.number="shapeA[1]"
              class="bg-white/10 text-white text-xs rounded px-1.5 py-0.5 border border-white/10 focus:border-indigo-400 outline-none"
            >
              <option :value="1">1</option>
              <option :value="2">2</option>
              <option :value="3">3</option>
              <option :value="4">4</option>
            </select>
          </label>
          <span v-if="shapeA[1] === 1" class="text-[10px] px-1.5 py-0.5 rounded bg-indigo-500/20 text-indigo-300 font-mono">
            Stride col = 0
          </span>
        </div>
      </div>

      <!-- Shape B Box -->
      <div class="bg-[#141b2d]/60 backdrop-blur-sm p-2.5 rounded-xl border border-amber-500/30 flex flex-col justify-between">
        <div class="flex items-center justify-between mb-1.5">
          <span class="text-xs font-bold text-amber-400 uppercase tracking-wider flex items-center gap-1.5">
            <span class="w-2 h-2 rounded-full bg-amber-500 inline-block"></span>
            Ma trận B: Shape [{{ shapeB[0] }}, {{ shapeB[1] }}]
          </span>
          <span class="text-[10px] font-mono text-slate-400">
            {{ shapeB[0] * shapeB[1] }} phần tử ({{ shapeB[0] * shapeB[1] * 8 }}B)
          </span>
        </div>
        <div class="flex items-center gap-2.5">
          <label class="text-xs text-slate-400 flex items-center gap-1">
            Hàng:
            <select
              v-model.number="shapeB[0]"
              class="bg-white/10 text-white text-xs rounded px-1.5 py-0.5 border border-white/10 focus:border-amber-400 outline-none"
            >
              <option :value="1">1</option>
              <option :value="2">2</option>
              <option :value="3">3</option>
              <option :value="4">4</option>
            </select>
          </label>
          <label class="text-xs text-slate-400 flex items-center gap-1">
            Cột:
            <select
              v-model.number="shapeB[1]"
              class="bg-white/10 text-white text-xs rounded px-1.5 py-0.5 border border-white/10 focus:border-amber-400 outline-none"
            >
              <option :value="1">1</option>
              <option :value="2">2</option>
              <option :value="3">3</option>
              <option :value="4">4</option>
            </select>
          </label>
          <span v-if="shapeB[0] === 1" class="text-[10px] px-1.5 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono">
            Stride row = 0
          </span>
        </div>
      </div>

      <!-- Result & Memory Savings Banner -->
      <div class="bg-[#141b2d]/60 backdrop-blur-sm p-2.5 rounded-xl border border-emerald-500/30 flex flex-col justify-between">
        <div class="flex items-center justify-between mb-1">
          <span class="text-xs font-bold text-emerald-400 uppercase tracking-wider flex items-center gap-1.5">
            <span class="w-2 h-2 rounded-full bg-emerald-500 inline-block"></span>
            Kết quả: Shape [{{ broadcastResult.outRows }}, {{ broadcastResult.outCols }}]
          </span>
          <span
            v-if="broadcastResult.isCompatible"
            class="text-[10px] px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 font-semibold"
          >
            Tương thích 100%
          </span>
          <span
            v-else
            class="text-[10px] px-2 py-0.5 rounded bg-rose-500/20 text-rose-300 font-semibold"
          >
            Lỗi Kích Thước!
          </span>
        </div>
        <div v-if="broadcastResult.isCompatible" class="text-xs text-slate-300 flex items-center justify-between mt-0.5">
          <div>
            Tiết kiệm RAM: <strong class="text-emerald-400 font-mono">{{ memoryStats.savedBytes }} bytes</strong>
            <span class="text-[10px] text-slate-400"> (-{{ memoryStats.savedPercent }}%)</span>
          </div>
          <div class="text-[10px] text-slate-400 font-mono">
            Phí mở rộng = 0 byte
          </div>
        </div>
        <div v-else class="text-xs text-rose-400">
          Hai chiều không bằng nhau và không có chiều nào bằng 1!
        </div>
      </div>
    </div>

    <!-- Stepper Navigation -->
    <div class="flex items-center justify-between bg-white/5 p-2 rounded-xl border border-white/10 text-xs mb-3">
      <div class="flex items-center gap-1.5">
        <span class="text-slate-400 font-medium mr-1 text-[11px]">Tiến trình:</span>
        <button
          v-for="s in [1, 2, 3, 4, 5]"
          :key="s"
          @click="setStep(s)"
          :class="[
            'w-6 h-6 rounded-lg font-bold text-xs transition-all flex items-center justify-center cursor-pointer',
            currentStep === s
              ? 'bg-gradient-to-r from-indigo-500 to-cyan-500 text-white shadow-md shadow-indigo-500/30'
              : currentStep > s
              ? 'bg-indigo-950 text-indigo-300 border border-indigo-700/50'
              : 'bg-white/5 text-slate-400 hover:text-slate-200'
          ]"
        >
          {{ s }}
        </button>
      </div>

      <!-- Step Description -->
      <div class="text-slate-300 text-[11px] font-medium hidden sm:block">
        <span v-if="currentStep === 1">Bước 1: Căn chỉnh Shape từ phải sang trái (Right-to-Left alignment)</span>
        <span v-else-if="currentStep === 2">Bước 2: Kiểm tra tính tương thích ($dim_A = dim_B$ hoặc một chiều $= 1$)</span>
        <span v-else-if="currentStep === 3">Bước 3: Gán Bước nhảy Stride = 0 cho chiều có kích thước 1</span>
        <span v-else-if="currentStep === 4">Bước 4: Con trỏ CPU quét mảng mà không copy thêm 1 byte RAM nào</span>
        <span v-else>Bước 5: Thực thi phép tính SIMD Vectorized ra ma trận kết quả</span>
      </div>

      <!-- Prev / Next / Toggle Expansion -->
      <div class="flex items-center gap-1.5">
        <button
          @click="prevStep"
          :disabled="currentStep === 1"
          class="px-2 py-0.5 rounded bg-white/5 hover:bg-white/10 border border-white/10 disabled:opacity-30 disabled:cursor-not-allowed text-slate-300 cursor-pointer text-xs"
        >
          &larr; Trước
        </button>
        <button
          @click="nextStep"
          :disabled="currentStep === 5"
          class="px-2 py-0.5 rounded bg-indigo-600 hover:bg-indigo-500 disabled:opacity-30 disabled:cursor-not-allowed text-white cursor-pointer text-xs"
        >
          Sau &rarr;
        </button>
        <button
          @click="isExpandedView = !isExpandedView"
          :class="[
            'px-2 py-0.5 rounded text-[11px] font-medium transition-all ml-1 cursor-pointer',
            isExpandedView
              ? 'bg-cyan-600/30 border border-cyan-500/50 text-cyan-300'
              : 'bg-white/5 text-slate-400 border border-white/10 hover:border-white/20'
          ]"
        >
          {{ isExpandedView ? 'Mở rộng ảo' : 'Gốc' }}
        </button>
      </div>
    </div>

    <!-- Visual Interactive Grids -->
    <div v-if="broadcastResult.isCompatible" class="grid grid-cols-1 lg:grid-cols-12 gap-3 items-center">
      <!-- Operand A Grid (4 cols) -->
      <div class="lg:col-span-4 bg-[#141c2e]/60 backdrop-blur-sm p-3 rounded-xl border border-indigo-500/30">
        <div class="flex items-center justify-between mb-2">
          <div class="font-bold text-xs text-indigo-400 flex items-center gap-1.5">
            <span class="w-2 h-2 rounded-full bg-indigo-500"></span>
            Ma trận A: [{{ shapeA[0] }}, {{ shapeA[1] }}]
          </div>
          <span v-if="isExpandedView && (broadcastResult.aExpandsRows || broadcastResult.aExpandsCols)" class="text-[10px] px-1.5 py-0.5 rounded bg-indigo-500/20 text-indigo-300 font-mono">
            Mở rộng ảo &rarr; [{{ broadcastResult.outRows }}, {{ broadcastResult.outCols }}]
          </span>
        </div>

        <!-- Matrix A Grid Cells -->
        <div
          class="grid gap-1 transition-all duration-300"
          :style="{
            gridTemplateRows: `repeat(${isExpandedView ? broadcastResult.outRows : shapeA[0]}, minmax(28px, 1fr))`,
            gridTemplateColumns: `repeat(${isExpandedView ? broadcastResult.outCols : shapeA[1]}, minmax(28px, 1fr))`
          }"
        >
          <template v-for="r in (isExpandedView ? broadcastResult.outRows : shapeA[0])" :key="'a-r-' + r">
            <div
              v-for="c in (isExpandedView ? broadcastResult.outCols : shapeA[1])"
              :key="'a-c-' + r + '-' + c"
              :class="[
                'rounded-lg flex flex-col items-center justify-center font-mono text-xs transition-all relative border',
                isVirtualA(r - 1, c - 1) && isExpandedView
                  ? 'border-dashed border-indigo-400/50 bg-indigo-950/40 text-indigo-300/80'
                  : 'border-indigo-500/50 bg-indigo-900/60 text-white font-bold shadow-sm'
              ]"
            >
              <span>{{ getValA(r - 1, c - 1) }}</span>
              <span v-if="isVirtualA(r - 1, c - 1) && isExpandedView" class="text-[8px] text-cyan-400 font-sans leading-none">
                stride=0
              </span>
            </div>
          </template>
        </div>
      </div>

      <!-- Plus Operator (1 col) -->
      <div class="lg:col-span-1 flex flex-col items-center justify-center text-slate-500 font-bold text-xl">
        <div class="w-7 h-7 rounded-full bg-white/5 flex items-center justify-center border border-white/10 text-indigo-300 shadow">
          +
        </div>
      </div>

      <!-- Operand B Grid (4 cols) -->
      <div class="lg:col-span-4 bg-[#141c2e]/60 backdrop-blur-sm p-3 rounded-xl border border-amber-500/30">
        <div class="flex items-center justify-between mb-2">
          <div class="font-bold text-xs text-amber-400 flex items-center gap-1.5">
            <span class="w-2 h-2 rounded-full bg-amber-500"></span>
            Ma trận B: [{{ shapeB[0] }}, {{ shapeB[1] }}]
          </div>
          <span v-if="isExpandedView && (broadcastResult.bExpandsRows || broadcastResult.bExpandsCols)" class="text-[10px] px-1.5 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono">
            Mở rộng ảo &rarr; [{{ broadcastResult.outRows }}, {{ broadcastResult.outCols }}]
          </span>
        </div>

        <!-- Matrix B Grid Cells -->
        <div
          class="grid gap-1 transition-all duration-300"
          :style="{
            gridTemplateRows: `repeat(${isExpandedView ? broadcastResult.outRows : shapeB[0]}, minmax(28px, 1fr))`,
            gridTemplateColumns: `repeat(${isExpandedView ? broadcastResult.outCols : shapeB[1]}, minmax(28px, 1fr))`
          }"
        >
          <template v-for="r in (isExpandedView ? broadcastResult.outRows : shapeB[0])" :key="'b-r-' + r">
            <div
              v-for="c in (isExpandedView ? broadcastResult.outCols : shapeB[1])"
              :key="'b-c-' + r + '-' + c"
              :class="[
                'rounded-lg flex flex-col items-center justify-center font-mono text-xs transition-all relative border',
                isVirtualB(r - 1, c - 1) && isExpandedView
                  ? 'border-dashed border-amber-400/50 bg-amber-950/40 text-amber-300/80'
                  : 'border-amber-500/50 bg-amber-900/60 text-white font-bold shadow-sm'
              ]"
            >
              <span>{{ getValB(r - 1, c - 1) }}</span>
              <span v-if="isVirtualB(r - 1, c - 1) && isExpandedView" class="text-[8px] text-amber-400 font-sans leading-none">
                stride=0
              </span>
            </div>
          </template>
        </div>
      </div>

      <!-- Equals Operator (1 col) -->
      <div class="lg:col-span-1 flex flex-col items-center justify-center text-slate-500 font-bold text-xl">
        <div class="w-7 h-7 rounded-full bg-white/5 flex items-center justify-center border border-white/10 text-emerald-300 shadow">
          =
        </div>
      </div>

      <!-- Output Result Grid (2 cols) -->
      <div class="lg:col-span-2 bg-[#141c2e]/60 backdrop-blur-sm p-2.5 rounded-xl border border-emerald-500/30">
        <div class="text-[11px] font-bold text-emerald-400 mb-1.5 flex items-center justify-between">
          <span>A + B</span>
          <span class="text-[10px] font-mono text-slate-400">[{{ broadcastResult.outRows }}, {{ broadcastResult.outCols }}]</span>
        </div>

        <div
          class="grid gap-1"
          :style="{
            gridTemplateRows: `repeat(${broadcastResult.outRows}, minmax(26px, 1fr))`,
            gridTemplateColumns: `repeat(${broadcastResult.outCols}, minmax(26px, 1fr))`
          }"
        >
          <template v-for="r in broadcastResult.outRows" :key="'out-r-' + r">
            <div
              v-for="c in broadcastResult.outCols"
              :key="'out-c-' + r + '-' + c"
              class="rounded bg-emerald-950/70 border border-emerald-500/40 text-emerald-300 flex items-center justify-center font-mono text-[11px] font-bold shadow-sm"
            >
              {{ getValA(r - 1, c - 1) + getValB(r - 1, c - 1) }}
            </div>
          </template>
        </div>
      </div>
    </div>

    <!-- Incompatible error state -->
    <div v-else class="p-4 rounded-xl bg-rose-950/30 border border-rose-500/40 text-center my-3">
      <div class="text-rose-400 font-bold text-xs mb-1">
        ValueError: operands could not be broadcast together with shapes ({{ shapeA[0] }}, {{ shapeA[1] }}) ({{ shapeB[0] }}, {{ shapeB[1] }})
      </div>
      <p class="text-[11px] text-slate-400">
        Theo chuẩn NumPy: Hai chiều tương thích khi và chỉ khi chúng bằng nhau, hoặc một trong hai chiều có kích thước là 1.
      </p>
    </div>

    <!-- Explanatory Technical Footer -->
    <div class="mt-3 pt-2.5 border-t border-white/10 flex flex-wrap items-center justify-between text-[11px] text-slate-400 gap-2">
      <div class="flex items-center gap-2">
        <span class="inline-block w-2 h-2 rounded-full bg-cyan-400 animate-pulse"></span>
        <span><strong>Bản chất phần cứng:</strong> Con trỏ C <code class="text-cyan-300 font-mono">ptr += stride</code> với <code class="text-cyan-300 font-mono">stride = 0</code> giúp lặp lại giá trị trong cache mà không cấp phát RAM mới.</span>
      </div>
      <div class="font-mono text-slate-400">
        NumPy Contiguous Buffer &bull; Zero-Copy Strides
      </div>
    </div>
  </div>
</template>

<style scoped>
.broadcast-visualizer select {
  cursor: pointer;
}
</style>
