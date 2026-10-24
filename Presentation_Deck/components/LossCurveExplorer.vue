<script setup lang="ts">
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'

const props = withDefaults(
  defineProps<{
    initialLr?: number
    steps?: number
  }>(),
  {
    initialLr: 0.1,
    steps: 20
  }
)

const emit = defineEmits<{
  (e: 'change:lr', lr: number): void
  (e: 'step', currentStep: number): void
  (e: 'reset'): void
}>()

// Hyperparameters
const lr = ref(props.initialLr)
const totalSteps = ref(props.steps)
const currentStep = ref(0)
const isPlaying = ref(false)
let playTimer: ReturnType<typeof setInterval> | null = null

// Functions definitions
type LossFunctionKey = 'mse' | 'sigmoid' | 'non_convex'

interface LossFunctionDef {
  name: string
  label: string
  wMin: number
  wMax: number
  wInit: number
  loss: (w: number) => number
  grad: (w: number) => number
  optimumW: number
  description: string
}

const functions: Record<LossFunctionKey, LossFunctionDef> = {
  mse: {
    name: 'Quadratic MSE',
    label: 'MSE Quadratic: L(w) = (w - 2.5)² + 1',
    wMin: -0.5,
    wMax: 5.5,
    wInit: 0.2,
    loss: (w: number) => (w - 2.5) * (w - 2.5) + 1,
    grad: (w: number) => 2 * (w - 2.5),
    optimumW: 2.5,
    description: 'Hàm lồi chuẩn tắc. Với η > 1.0 bước nhảy bắt đầu phân kỳ (diverge); với η = 0.1-0.3 hội tụ mượt mà.'
  },
  sigmoid: {
    name: 'Log-Loss / Sigmoid',
    label: 'Log-Loss Sigmoid: -ln(σ(w-2)) + 0.15w²',
    wMin: -3.0,
    wMax: 4.5,
    wInit: -2.0,
    loss: (w: number) => {
      const z = w - 2.0
      const sig = 1 / (1 + Math.exp(-Math.max(-15, Math.min(15, z))))
      return -Math.log(Math.max(1e-7, sig)) + 0.15 * w * w
    },
    grad: (w: number) => {
      const z = w - 2.0
      const sig = 1 / (1 + Math.exp(-Math.max(-15, Math.min(15, z))))
      return (sig - 1) + 0.3 * w
    },
    optimumW: 1.5,
    description: 'Mô phỏng mất mát phân loại nhị phân. Vùng w < 0 gradient rất phẳng (bão hoà hàm kích hoạt).'
  },
  non_convex: {
    name: 'Non-Convex Curve',
    label: 'Non-Convex Double-Well: 0.5w⁴ - 2w² + 0.3w + 3',
    wMin: -2.5,
    wMax: 2.5,
    wInit: -0.5,
    loss: (w: number) => 0.5 * Math.pow(w, 4) - 2 * Math.pow(w, 2) + 0.3 * w + 3,
    grad: (w: number) => 2 * Math.pow(w, 3) - 4 * w + 0.3,
    optimumW: 1.35,
    description: 'Cảnh quan phi lồi có cực tiểu địa phương và rào cản thế năng. Học thấp bị kẹt, học cao vượt rào.'
  }
}

const selectedFuncKey = ref<LossFunctionKey>('mse')
const currentFunc = computed(() => functions[selectedFuncKey.value])

// Initial starting weight
const wStart = ref(functions.mse.wInit)

watch(selectedFuncKey, (newKey) => {
  wStart.value = functions[newKey].wInit
  resetSimulation()
})

// Trajectory calculation
interface StepPoint {
  step: number
  w: number
  loss: number
  grad: number
}

const trajectory = computed<StepPoint[]>(() => {
  const fn = currentFunc.value
  const points: StepPoint[] = []
  let w = wStart.value

  for (let t = 0; t <= totalSteps.value; t++) {
    const l = fn.loss(w)
    const g = fn.grad(w)
    points.push({ step: t, w, loss: l, grad: g })

    // Check divergence threshold
    if (Math.abs(w) > 25 || isNaN(w) || isNaN(l)) {
      break
    }

    // Gradient descent step: w_{t+1} = w_t - eta * grad
    w = w - lr.value * g
  }

  return points
})

// Convergence evaluation
const convergenceStatus = computed(() => {
  const points = trajectory.value
  if (points.length === 0) return { type: 'underfit', label: 'Chưa tính toán', color: 'amber' }

  const lastPoint = points[points.length - 1]
  const fn = currentFunc.value

  // Check if diverged or exploded
  if (points.length <= totalSteps.value && Math.abs(lastPoint.w) > 15) {
    return {
      type: 'diverge',
      label: 'Phân kỳ / Bắn khỏi cực tiểu (Overshooting / Diverging)',
      badgeClass: 'bg-rose-500/20 text-rose-300 border-rose-500/40',
      advice: 'Tốc độ học (Learning Rate) quá lớn! Cần giảm η để tránh dao động nổ.'
    }
  }

  // Check if oscillating wildly
  if (points.length >= 4) {
    const p1 = points[points.length - 1].w
    const p2 = points[points.length - 2].w
    const p3 = points[points.length - 3].w
    if (Math.abs(p1 - p2) > 2.0 && Math.abs(p2 - p3) > 2.0) {
      return {
        type: 'diverge',
        label: 'Dao động quá mức (Severe Oscillation)',
        badgeClass: 'bg-rose-500/20 text-rose-300 border-rose-500/40',
        advice: 'Bước nhảy vượt quá độ dốc của hàm mất mát. Hãy hạ η xuống.'
      }
    }
  }

  // Check proximity to optimum
  const distToOpt = Math.abs(lastPoint.w - fn.optimumW)
  const gradMag = Math.abs(lastPoint.grad)

  if (distToOpt < 0.1 || gradMag < 0.05) {
    return {
      type: 'optimal',
      label: 'Hội tụ tối ưu (Optimal Convergence)',
      badgeClass: 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40',
      advice: 'Trọng số đã chạm đáy hàm mất mát một cách hoàn hảo. Gradient tiến gần 0.'
    }
  }

  // If slow progress
  return {
    type: 'underfit',
    label: 'Hội tụ chậm / Chưa tới đáy (Slow / Underfitting)',
    badgeClass: 'bg-amber-500/20 text-amber-300 border-amber-500/40',
    advice: 'Tốc độ học quá thận trọng hoặc số epochs chưa đủ. Hãy tăng nhẹ η hoặc tăng số bước.'
  }
})

// Current active point in stepper
const activePoint = computed<StepPoint>(() => {
  const points = trajectory.value
  const idx = Math.min(currentStep.value, points.length - 1)
  return points[idx] ?? { step: 0, w: 0, loss: 0, grad: 0 }
})

// SVG Plot dimensions & scale
const svgWidth = 620
const svgHeight = 240
const padding = { top: 20, right: 30, bottom: 35, left: 45 }

const plotBounds = computed(() => {
  const fn = currentFunc.value
  const wMin = fn.wMin
  const wMax = fn.wMax

  // Sample losses along domain
  let lMin = Infinity
  let lMax = -Infinity
  for (let x = wMin; x <= wMax; x += (wMax - wMin) / 80) {
    const val = fn.loss(x)
    if (!isNaN(val)) {
      if (val < lMin) lMin = val
      if (val > lMax) lMax = val
    }
  }

  // Account for trajectory points if within reason
  for (const pt of trajectory.value) {
    if (pt.w >= wMin - 1 && pt.w <= wMax + 1) {
      if (pt.loss < lMin) lMin = pt.loss
      if (pt.loss > lMax && pt.loss < 25) lMax = pt.loss
    }
  }

  lMin = Math.max(0, Math.floor(lMin - 0.5))
  lMax = Math.min(20, Math.ceil(lMax + 1.0))
  if (lMax <= lMin) lMax = lMin + 5

  return { wMin, wMax, lMin, lMax }
})

function scaleX(w: number): number {
  const { wMin, wMax } = plotBounds.value
  const innerW = svgWidth - padding.left - padding.right
  return padding.left + ((w - wMin) / (wMax - wMin)) * innerW
}

function scaleY(loss: number): number {
  const { lMin, lMax } = plotBounds.value
  const innerH = svgHeight - padding.top - padding.bottom
  const clampedLoss = Math.max(lMin, Math.min(lMax, loss))
  return svgHeight - padding.bottom - ((clampedLoss - lMin) / (lMax - lMin)) * innerH
}

// Generate continuous curve path
const curveSvgPath = computed(() => {
  const { wMin, wMax } = plotBounds.value
  const fn = currentFunc.value
  const samples = 100
  const step = (wMax - wMin) / samples

  let d = ''
  for (let i = 0; i <= samples; i++) {
    const w = wMin + i * step
    const l = fn.loss(w)
    const x = scaleX(w)
    const y = scaleY(l)
    if (i === 0) d += `M ${x.toFixed(1)} ${y.toFixed(1)}`
    else d += ` L ${x.toFixed(1)} ${y.toFixed(1)}`
  }
  return d
})

// Trajectory SVG Polyline points
const trajectorySvgPath = computed(() => {
  const pts = trajectory.value.slice(0, currentStep.value + 1)
  if (pts.length === 0) return ''
  return pts.map(p => `${scaleX(p.w).toFixed(1)},${scaleY(p.loss).toFixed(1)}`).join(' ')
})

// Tangent line at active point
const tangentLine = computed(() => {
  const pt = activePoint.value
  const deltaW = 0.5
  const w1 = pt.w - deltaW
  const w2 = pt.w + deltaW
  const l1 = pt.loss - pt.grad * deltaW
  const l2 = pt.loss + pt.grad * deltaW
  return {
    x1: scaleX(w1),
    y1: scaleY(l1),
    x2: scaleX(w2),
    y2: scaleY(l2)
  }
})

// Interactive handlers
function handleLrChange(newLr: number) {
  lr.value = newLr
  emit('change:lr', newLr)
}

function stepForward() {
  if (currentStep.value < trajectory.value.length - 1) {
    currentStep.value++
    emit('step', currentStep.value)
  } else {
    pause()
  }
}

function stepBackward() {
  if (currentStep.value > 0) {
    currentStep.value--
    emit('step', currentStep.value)
  }
}

function togglePlay() {
  if (isPlaying.value) {
    pause()
  } else {
    play()
  }
}

function play() {
  if (currentStep.value >= trajectory.value.length - 1) {
    currentStep.value = 0
  }
  isPlaying.value = true
  if (playTimer) clearInterval(playTimer)
  playTimer = setInterval(() => {
    if (currentStep.value < trajectory.value.length - 1) {
      stepForward()
    } else {
      pause()
    }
  }, 250)
}

function pause() {
  isPlaying.value = false
  if (playTimer) {
    clearInterval(playTimer)
    playTimer = null
  }
}

function resetSimulation() {
  pause()
  currentStep.value = 0
  emit('reset')
}

// Set step manually via slider
function onStepSlider(val: number) {
  currentStep.value = val
  emit('step', val)
}

onUnmounted(() => {
  if (playTimer) clearInterval(playTimer)
})
</script>

<template>
  <div class="loss-curve-explorer w-full rounded-xl bg-[#111827]/80 backdrop-blur-md border border-white/10 p-3 sm:p-4 shadow-xl text-slate-100 font-sans my-2 select-none">
    <!-- Header -->
    <div class="flex flex-wrap items-center justify-between gap-2 pb-2 border-b border-white/10">
      <div class="flex items-center gap-2.5">
        <div class="w-7 h-7 rounded-lg bg-gradient-to-tr from-cyan-500 to-indigo-500 flex items-center justify-center font-bold text-white shadow-md shadow-cyan-500/20 text-xs">
          GD
        </div>
        <div>
          <h3 class="text-sm font-display font-bold text-white flex items-center gap-2">
            Loss Landscape & Gradient Descent Explorer
            <span :class="['text-[10px] px-2 py-0.5 rounded-full font-semibold border', convergenceStatus.badgeClass]">
              {{ convergenceStatus.label }}
            </span>
          </h3>
          <p class="text-[11px] text-slate-400 leading-tight">
            Khảo sát động học cập nhật trọng số: <code class="text-cyan-300 font-mono">w_{t+1} = w_t - η &times; &nabla;L(w_t)</code>
          </p>
        </div>
      </div>

      <!-- Function Switcher -->
      <div class="flex items-center bg-white/5 p-0.5 rounded-lg border border-white/10 text-xs">
        <button
          v-for="(fn, key) in functions"
          :key="key"
          @click="selectedFuncKey = key as LossFunctionKey"
          :class="[
            'px-2 py-0.5 rounded text-[11px] transition-all font-medium cursor-pointer',
            selectedFuncKey === key
              ? 'bg-indigo-600 text-white shadow'
              : 'text-slate-400 hover:text-slate-200'
          ]"
        >
          {{ fn.name }}
        </button>
      </div>
    </div>

    <!-- Sliders and Telemetry Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-3 my-2.5">
      <!-- Controls Panel (5 cols) -->
      <div class="lg:col-span-5 bg-[#141c2e]/60 backdrop-blur-sm p-3 rounded-xl border border-white/10 flex flex-col justify-between space-y-3">
        <!-- Learning Rate Slider -->
        <div>
          <div class="flex items-center justify-between text-xs mb-1">
            <span class="font-semibold text-slate-300 flex items-center gap-1.5">
              <span class="w-2 h-2 rounded-full bg-cyan-400 inline-block"></span>
              Tốc độ học (&eta; Learning Rate):
            </span>
            <span class="font-mono font-bold text-cyan-300 bg-cyan-950/60 px-2 py-0.5 rounded border border-cyan-800/40 text-[11px]">
              {{ lr.toFixed(2) }}
            </span>
          </div>
          <input
            type="range"
            :value="lr"
            min="0.01"
            max="1.20"
            step="0.01"
            @input="handleLrChange(parseFloat(($event.target as HTMLInputElement).value))"
            class="w-full accent-cyan-400 cursor-pointer h-1 bg-slate-700 rounded-lg appearance-none"
          />
          <div class="flex justify-between text-[10px] text-slate-500 mt-0.5 font-mono">
            <span>0.01 (Chậm)</span>
            <span>0.30 (Chuẩn)</span>
            <span>1.20 (Bung/Phân kỳ)</span>
          </div>
        </div>

        <!-- Steps / Epochs Slider -->
        <div>
          <div class="flex items-center justify-between text-xs mb-1">
            <span class="font-semibold text-slate-300 flex items-center gap-1.5">
              <span class="w-2 h-2 rounded-full bg-indigo-400 inline-block"></span>
              Số bước tối ưu (Epochs / Steps):
            </span>
            <span class="font-mono font-bold text-indigo-300 bg-indigo-950/60 px-2 py-0.5 rounded border border-indigo-800/40 text-[11px]">
              {{ totalSteps }} bước
            </span>
          </div>
          <input
            type="range"
            v-model.number="totalSteps"
            min="5"
            max="50"
            step="1"
            class="w-full accent-indigo-400 cursor-pointer h-1 bg-slate-700 rounded-lg appearance-none"
          />
          <div class="flex justify-between text-[10px] text-slate-500 mt-0.5 font-mono">
            <span>5 bước</span>
            <span>25 bước</span>
            <span>50 bước</span>
          </div>
        </div>

        <!-- Animation Stepper Controls -->
        <div class="pt-2 border-t border-white/10 flex items-center justify-between">
          <div class="flex items-center gap-1">
            <button
              @click="togglePlay"
              :class="[
                'px-2.5 py-1 rounded-lg text-xs font-semibold flex items-center gap-1 transition-all shadow cursor-pointer',
                isPlaying
                  ? 'bg-amber-600 hover:bg-amber-500 text-white'
                  : 'bg-indigo-600 hover:bg-indigo-500 text-white'
              ]"
            >
              <span>{{ isPlaying ? 'Tạm Dừng' : 'Chạy Quỹ Đạo' }}</span>
            </button>
            <button
              @click="stepBackward"
              :disabled="currentStep === 0"
              class="px-2 py-1 rounded-lg bg-white/5 hover:bg-white/10 border border-white/10 disabled:opacity-30 disabled:cursor-not-allowed text-xs text-slate-300 cursor-pointer"
              title="Bước trước"
            >
              &larr;
            </button>
            <button
              @click="stepForward"
              :disabled="currentStep >= trajectory.length - 1"
              class="px-2 py-1 rounded-lg bg-white/5 hover:bg-white/10 border border-white/10 disabled:opacity-30 disabled:cursor-not-allowed text-xs text-slate-300 cursor-pointer"
              title="Bước sau"
            >
              &rarr;
            </button>
            <button
              @click="resetSimulation"
              class="px-2 py-1 rounded-lg bg-white/5 hover:bg-white/10 border border-white/10 text-xs text-slate-400 hover:text-slate-200 cursor-pointer"
            >
              Reset
            </button>
          </div>

          <div class="text-[11px] font-mono text-slate-300">
            Bước: <strong class="text-cyan-400">{{ activePoint.step }}</strong> / {{ totalSteps }}
          </div>
        </div>

        <!-- Telemetry Cards -->
        <div class="grid grid-cols-3 gap-2 pt-2 border-t border-white/10">
          <div class="bg-[#172033]/60 p-2 rounded-lg border border-white/10">
            <div class="text-[10px] text-slate-400 uppercase font-semibold">Trọng số w</div>
            <div class="text-xs font-bold font-mono text-cyan-300 truncate mt-0.5">
              {{ activePoint.w.toFixed(3) }}
            </div>
          </div>
          <div class="bg-[#172033]/60 p-2 rounded-lg border border-white/10">
            <div class="text-[10px] text-slate-400 uppercase font-semibold">Loss L(w)</div>
            <div class="text-xs font-bold font-mono text-emerald-300 truncate mt-0.5">
              {{ activePoint.loss.toFixed(3) }}
            </div>
          </div>
          <div class="bg-[#172033]/60 p-2 rounded-lg border border-white/10">
            <div class="text-[10px] text-slate-400 uppercase font-semibold">Gradient</div>
            <div class="text-xs font-bold font-mono text-amber-300 truncate mt-0.5">
              {{ activePoint.grad.toFixed(3) }}
            </div>
          </div>
        </div>
      </div>

      <!-- Interactive SVG Graph (7 cols) -->
      <div class="lg:col-span-7 bg-[#111827]/80 backdrop-blur-sm p-2.5 rounded-xl border border-white/10 flex flex-col justify-between">
        <!-- SVG Canvas -->
        <div class="relative w-full overflow-hidden rounded-lg bg-[#070b13] border border-white/10">
          <svg
            :viewBox="`0 0 ${svgWidth} ${svgHeight}`"
            class="w-full h-auto block select-none"
          >
            <!-- Coordinate Grid lines -->
            <g stroke="#1e293b" stroke-dasharray="3,3" stroke-width="1">
              <line :x1="padding.left" :y1="scaleY(2)" :x2="svgWidth - padding.right" :y2="scaleY(2)" />
              <line :x1="padding.left" :y1="scaleY(5)" :x2="svgWidth - padding.right" :y2="scaleY(5)" />
              <line :x1="padding.left" :y1="scaleY(10)" :x2="svgWidth - padding.right" :y2="scaleY(10)" />
              <!-- Vertical optimum marker -->
              <line
                :x1="scaleX(currentFunc.optimumW)"
                :y1="padding.top"
                :x2="scaleX(currentFunc.optimumW)"
                :y2="svgHeight - padding.bottom"
                stroke="#10b981"
                stroke-width="1.5"
                stroke-dasharray="4,4"
              />
            </g>

            <!-- Optimum indicator text -->
            <text
              :x="scaleX(currentFunc.optimumW) + 5"
              :y="padding.top + 12"
              fill="#34d399"
              font-size="10"
              font-family="'JetBrains Mono', monospace"
              font-weight="bold"
            >
              Đáy tối ưu w* = {{ currentFunc.optimumW }}
            </text>

            <!-- Continuous Loss Function Path -->
            <path
              :d="curveSvgPath"
              fill="none"
              stroke="#6366f1"
              stroke-width="2.5"
              stroke-linecap="round"
              stroke-linejoin="round"
            />

            <!-- Trajectory Path (Points connected by lines) -->
            <polyline
              :points="trajectorySvgPath"
              fill="none"
              stroke="#06b6d4"
              stroke-width="2"
              stroke-dasharray="4,3"
            />

            <!-- Trajectory point circles -->
            <template v-for="(pt, idx) in trajectory.slice(0, currentStep + 1)" :key="idx">
              <circle
                :cx="scaleX(pt.w)"
                :cy="scaleY(pt.loss)"
                :r="idx === currentStep ? 5 : 2.5"
                :fill="idx === currentStep ? '#f59e0b' : '#22d3ee'"
                :stroke="idx === currentStep ? '#ffffff' : '#0e7490'"
                stroke-width="1.5"
                class="transition-all"
              />
            </template>

            <!-- Tangent Slope Line at Active Point -->
            <line
              :x1="tangentLine.x1"
              :y1="tangentLine.y1"
              :x2="tangentLine.x2"
              :y2="tangentLine.y2"
              stroke="#f59e0b"
              stroke-width="2"
              stroke-linecap="round"
            />

            <!-- Active Point Tooltip / Glow Pin -->
            <g :transform="`translate(${scaleX(activePoint.w)}, ${scaleY(activePoint.loss)})`">
              <circle r="8" fill="none" stroke="#f59e0b" stroke-width="1.5" class="animate-ping opacity-75" />
            </g>

            <!-- Axes & labels -->
            <line
              :x1="padding.left"
              :y1="svgHeight - padding.bottom"
              :x2="svgWidth - padding.right"
              :y2="svgHeight - padding.bottom"
              stroke="#475569"
              stroke-width="1.5"
            />
            <text
              :x="svgWidth - padding.right - 10"
              :y="svgHeight - padding.bottom + 20"
              fill="#94a3b8"
              font-size="10"
              font-family="'Plus Jakarta Sans', system-ui, sans-serif"
              font-weight="bold"
            >
              Trọng số w
            </text>
            <text
              :x="padding.left"
              :y="padding.top - 5"
              fill="#94a3b8"
              font-size="10"
              font-family="'Plus Jakarta Sans', system-ui, sans-serif"
              font-weight="bold"
            >
              Hàm Mất Mát L(w)
            </text>
          </svg>
        </div>

        <!-- Advice & Diagnostic Banner -->
        <div class="mt-2 p-2 rounded-lg bg-[#0e1422]/60 border border-white/10 text-[11px] text-slate-300 flex items-center justify-between">
          <div class="flex items-center gap-1.5 truncate">
            <span class="px-1.5 py-0.5 rounded text-[10px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30 font-mono">CHẨN ĐOÁN</span>
            <span class="text-slate-300 truncate">{{ convergenceStatus.advice }}</span>
          </div>
          <span class="text-[10px] font-mono text-slate-500 shrink-0 ml-2">w_0 = {{ wStart }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.loss-curve-explorer input[type="range"]::-webkit-slider-thumb {
  -webkit-appearance: none;
  height: 14px;
  width: 14px;
  border-radius: 50%;
  background: #ffffff;
  cursor: pointer;
  box-shadow: 0 0 8px rgba(99, 102, 241, 0.5);
}
</style>
