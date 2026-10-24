<script setup lang="ts">
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'

interface FlywheelNode {
  id: number
  title: string
  subtitle: string
  icon: string
  color: string
  borderClass: string
  bgClass: string
  glowClass: string
  description: string
  metric: string
}

const props = withDefaults(
  defineProps<{
    activeNode?: number
    speed?: number
  }>(),
  {
    activeNode: 0,
    speed: 1.0
  }
)

const emit = defineEmits<{
  (e: 'node-click', payload: { index: number; node: FlywheelNode }): void
  (e: 'cycle-complete', payload: { cycleCount: number; speed: number }): void
}>()

// Nodes definition
const nodes: FlywheelNode[] = [
  {
    id: 0,
    title: 'More Users',
    subtitle: 'Nhiều Người Dùng Hơn',
    icon: '01',
    color: '#6366f1',
    borderClass: 'border-indigo-500',
    bgClass: 'bg-indigo-950/60',
    glowClass: 'shadow-[0_0_25px_rgba(99,102,241,0.4)]',
    description: 'Sản phẩm vượt trội thu hút lượng lớn người dùng tương tác tự nhiên, mở rộng cơ sở khách hàng và tần suất sử dụng.',
    metric: 'Network Effect & Customer Acquisition'
  },
  {
    id: 1,
    title: 'More Data',
    subtitle: 'Nhiều Dữ Liệu Hành Vi Hơn',
    icon: '02',
    color: '#06b6d4',
    borderClass: 'border-cyan-500',
    bgClass: 'bg-cyan-950/60',
    glowClass: 'shadow-[0_0_25px_rgba(6,182,212,0.4)]',
    description: 'Hàng triệu tương tác sản sinh dữ liệu biên (Edge Cases & Long-tail) độc quyền mà đối thủ không thể cào từ internet.',
    metric: 'Proprietary Real-world Telemetry'
  },
  {
    id: 2,
    title: 'Better AI Models',
    subtitle: 'Mô Hình AI Thông Minh Hơn',
    icon: '03',
    color: '#10b981',
    borderClass: 'border-emerald-500',
    bgClass: 'bg-emerald-950/60',
    glowClass: 'shadow-[0_0_25px_rgba(16,185,129,0.4)]',
    description: 'Dữ liệu chuyên biệt được tự động lọc và đưa vào huấn luyện liên tục (Continuous Fine-tuning & RLHF), giảm thiểu ảo giác.',
    metric: 'Domain-specific SOTA Accuracy'
  },
  {
    id: 3,
    title: 'Superior Product',
    subtitle: 'Sản Phẩm Vượt Trội Hơn',
    icon: '04',
    color: '#f59e0b',
    borderClass: 'border-amber-500',
    bgClass: 'bg-amber-950/60',
    glowClass: 'shadow-[0_0_25px_rgba(245,158,11,0.4)]',
    description: 'Tính năng AI cá nhân hoá cao mang lại trải nghiệm khách hàng vượt trội, tạo chi phí chuyển đổi (Switching Cost) cao.',
    metric: 'Defensible AI Economic Moat'
  }
]

// State
const currentActive = ref(props.activeNode)
const currentSpeed = ref(props.speed)
const isSpinning = ref(false)
const cycleCount = ref(0)
let spinTimer: ReturnType<typeof setInterval> | null = null

// Case studies
type CaseStudyKey = 'seven_eleven' | 'tesla_fleet'

interface CaseStudy {
  title: string
  tag: string
  quote: string
  details: {
    users: string
    data: string
    models: string
    product: string
  }
}

const caseStudies: Record<CaseStudyKey, CaseStudy> = {
  seven_eleven: {
    title: '7-Eleven Japan: Tanpin Kanri (Quản Trị Từng Món Hàng)',
    tag: 'Bán Lẻ Thông Minh & Dự Báo Thời Gian Thực',
    quote: 'Không bán những gì cửa hàng có — Bán những gì khách hàng cần vào đúng khoảnh khắc họ bước vào.',
    details: {
      users: 'Hàng triệu khách hàng ghé chuỗi cửa hàng 7-Eleven mỗi ngày trên khắp Nhật Bản.',
      data: 'Thu ngân bấm nút ghi nhận nhóm tuổi/giới tính tại POS kết hợp dữ liệu thời tiết & lễ hội theo giờ.',
      models: 'Hệ thống AI phân tích và đưa ra giả thuyết đặt hàng (Hypothesis-Verification) cho từng SKU.',
      product: 'Kệ hàng tươi sống luôn đầy ắp đúng món hot mà tỷ lệ tồn kho hủy gần như bằng 0.'
    }
  },
  tesla_fleet: {
    title: 'Tesla / Waymo: Hạm Đội Xe Tự Hành & Shadow Mode',
    tag: 'AI Moat Tự Động Thu Thập Edge Cases',
    quote: 'Một triệu chiếc xe chạy trên đường chính là một triệu phòng thí nghiệm thu thập dữ liệu tự động.',
    details: {
      users: 'Hơn 5 triệu xe Tesla lăn bánh toàn cầu mỗi ngày trong mọi điều kiện thời tiết thực tế.',
      data: 'Mỗi khi tài xế can thiệp (Disengagement) hoặc gặp tình huống lạ, video được nén gửi về máy chủ.',
      models: 'Siêu máy tính Dojo huấn luyện Neural Network trên hàng triệu video clip tình huống hiếm gặp.',
      product: 'Bản cập nhật OTA FSD cải thiện khả năng lái an toàn, tiếp tục thúc đẩy doanh số bán xe mới.'
    }
  }
}

const selectedCaseKey = ref<CaseStudyKey>('seven_eleven')
const currentCase = computed(() => caseStudies[selectedCaseKey.value])

// Active node object
const activeNodeObj = computed(() => nodes[currentActive.value] ?? nodes[0])

// Node click handler
function handleNodeClick(index: number) {
  currentActive.value = index
  emit('node-click', { index, node: nodes[index] })
}

// Spin Step
function advanceOneStep() {
  const next = (currentActive.value + 1) % 4
  currentActive.value = next
  if (next === 0) {
    cycleCount.value++
    emit('cycle-complete', { cycleCount: cycleCount.value, speed: currentSpeed.value })
  }
  emit('node-click', { index: next, node: nodes[next] })
}

// Spin controls
function spinOnce() {
  if (isSpinning.value) return
  isSpinning.value = true
  let stepsLeft = 4
  const intervalMs = Math.max(200, Math.round(750 / currentSpeed.value))

  const interval = setInterval(() => {
    advanceOneStep()
    stepsLeft--
    if (stepsLeft <= 0) {
      clearInterval(interval)
      isSpinning.value = false
    }
  }, intervalMs)
}

function toggleContinuousSpin() {
  if (isSpinning.value) {
    stopSpin()
  } else {
    startContinuousSpin()
  }
}

function startContinuousSpin() {
  isSpinning.value = true
  const intervalMs = Math.max(250, Math.round(900 / currentSpeed.value))
  if (spinTimer) clearInterval(spinTimer)
  spinTimer = setInterval(() => {
    advanceOneStep()
  }, intervalMs)
}

function stopSpin() {
  isSpinning.value = false
  if (spinTimer) {
    clearInterval(spinTimer)
    spinTimer = null
  }
}

function setSpeed(s: number) {
  currentSpeed.value = s
  if (isSpinning.value && spinTimer) {
    stopSpin()
    startContinuousSpin()
  }
}

// Node positions on the circular ring (radius = 78, center = 120, 120)
const ringCenter = 120
const ringRadius = 78

function getNodeCoords(index: number) {
  // 0: Top (-90 deg), 1: Right (0 deg), 2: Bottom (90 deg), 3: Left (180 deg)
  const angleDeg = -90 + index * 90
  const angleRad = (angleDeg * Math.PI) / 180
  const x = ringCenter + ringRadius * Math.cos(angleRad)
  const y = ringCenter + ringRadius * Math.sin(angleRad)
  return { x, y }
}

onUnmounted(() => {
  stopSpin()
})
</script>

<template>
  <div class="data-flywheel w-full rounded-xl bg-[#111827]/80 backdrop-blur-md border border-white/10 p-3 shadow-xl text-slate-100 font-sans my-2 select-none">
    <!-- Header -->
    <div class="flex flex-wrap items-center justify-between gap-2 pb-2 border-b border-white/10">
      <div class="flex items-center gap-2.5">
        <div class="w-7 h-7 rounded-lg bg-gradient-to-tr from-indigo-500 via-cyan-400 to-emerald-400 flex items-center justify-center font-bold text-white shadow-md shadow-indigo-500/20 text-xs">
          AI
        </div>
        <div>
          <h3 class="text-sm font-display font-bold text-white flex items-center gap-2">
            Vòng Lặp Bánh Đà Dữ Liệu (AI Moat & Data Flywheel)
            <span class="text-[10px] px-2 py-0.5 rounded-full font-semibold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
              Chu Trình Tự Gia Tốc
            </span>
          </h3>
          <p class="text-[11px] text-slate-400 leading-tight">
            Cơ chế tạo hào phòng thủ kinh tế không thể sao chép thông qua dữ liệu độc quyền và vòng phản hồi người dùng
          </p>
        </div>
      </div>

      <!-- Case study toggle -->
      <div class="flex items-center bg-white/5 p-0.5 rounded-lg border border-white/10 text-xs">
        <button
          @click="selectedCaseKey = 'seven_eleven'"
          :class="[
            'px-2.5 py-0.5 rounded text-[11px] transition-all font-medium cursor-pointer',
            selectedCaseKey === 'seven_eleven'
              ? 'bg-indigo-600 text-white shadow'
              : 'text-slate-400 hover:text-slate-200'
          ]"
        >
          7-Eleven Japan
        </button>
        <button
          @click="selectedCaseKey = 'tesla_fleet'"
          :class="[
            'px-2.5 py-0.5 rounded text-[11px] transition-all font-medium cursor-pointer',
            selectedCaseKey === 'tesla_fleet'
              ? 'bg-cyan-600 text-white shadow'
              : 'text-slate-400 hover:text-slate-200'
          ]"
        >
          Tesla / Waymo Fleet
        </button>
      </div>
    </div>

    <!-- Main Layout: Ring Stage (left) + Analysis & Case Study (right) -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-3 my-2 items-center">
      <!-- Flywheel Ring Canvas (5 cols) -->
      <div class="lg:col-span-5 bg-[#0e1424]/60 p-2.5 rounded-xl border border-white/10 flex flex-col items-center justify-center relative overflow-hidden">
        <!-- SVG Ring -->
        <div class="relative w-[240px] h-[240px]">
          <svg viewBox="0 0 240 240" class="w-full h-full select-none">
            <defs>
              <linearGradient id="flywheelGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#6366f1" />
                <stop offset="33%" stop-color="#06b6d4" />
                <stop offset="66%" stop-color="#10b981" />
                <stop offset="100%" stop-color="#f59e0b" />
              </linearGradient>
              <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
                <feGaussianBlur stdDeviation="4" result="blur" />
                <feComposite in="SourceGraphic" in2="blur" operator="over" />
              </filter>
            </defs>

            <!-- Circular dashed guide track -->
            <circle
              :cx="ringCenter"
              :cy="ringCenter"
              :r="ringRadius"
              fill="none"
              stroke="#1e293b"
              stroke-width="2.5"
              stroke-dasharray="5,5"
            />

            <!-- Active rotating ring highlight -->
            <circle
              :cx="ringCenter"
              :cy="ringCenter"
              :r="ringRadius"
              fill="none"
              stroke="url(#flywheelGradient)"
              stroke-width="3"
              stroke-dasharray="110 380"
              :transform="`rotate(${currentActive * 90 - 90} ${ringCenter} ${ringCenter})`"
              class="transition-all duration-500 ease-out"
              filter="url(#glow)"
            />

            <!-- Directional curved arrows between nodes -->
            <path
              v-for="i in 4"
              :key="'arrow-' + i"
              :d="`M ${getNodeCoords(i - 1).x} ${getNodeCoords(i - 1).y} A ${ringRadius} ${ringRadius} 0 0 1 ${getNodeCoords(i % 4).x} ${getNodeCoords(i % 4).y}`"
              fill="none"
              :stroke="currentActive === i - 1 ? nodes[i - 1].color : '#334155'"
              :stroke-width="currentActive === i - 1 ? '2.5' : '1.5'"
              stroke-linecap="round"
              class="transition-all duration-300"
            />
          </svg>

          <!-- Interactive Node Buttons placed absolutely -->
          <div
            v-for="(n, idx) in nodes"
            :key="n.id"
            @click="handleNodeClick(idx)"
            :class="[
              'absolute w-14 h-14 -ml-7 -mt-7 rounded-xl flex flex-col items-center justify-center p-1 text-center cursor-pointer transition-all duration-300 border',
              currentActive === idx
                ? `${n.bgClass} ${n.borderClass} ${n.glowClass} scale-105 z-10 font-bold text-white`
                : 'bg-[#141d30]/90 border-white/10 text-slate-400 hover:border-white/30 hover:scale-105'
            ]"
            :style="{
              left: `${getNodeCoords(idx).x}px`,
              top: `${getNodeCoords(idx).y}px`
            }"
          >
            <span class="text-[10px] font-mono font-bold px-1 rounded bg-white/10 border border-white/20 mb-0.5 leading-none">{{ n.icon }}</span>
            <span class="text-[9px] font-bold leading-tight line-clamp-2 text-center">
              {{ n.title }}
            </span>
          </div>

          <!-- Central Moat Core Hub -->
          <div class="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
            <div class="w-12 h-12 rounded-full bg-gradient-to-tr from-indigo-950 to-slate-900 border border-white/20 flex flex-col items-center justify-center shadow-lg">
              <span class="text-[8px] uppercase tracking-widest text-slate-400 font-bold leading-none">Vòng</span>
              <span class="text-xs font-bold font-mono text-cyan-300 leading-tight">{{ cycleCount }}</span>
            </div>
          </div>
        </div>

        <!-- Spin Controls & Speed Bar -->
        <div class="w-full flex items-center justify-between pt-2 mt-1.5 border-t border-white/10 text-xs">
          <div class="flex items-center gap-1.5">
            <button
              @click="spinOnce"
              :disabled="isSpinning"
              class="px-2.5 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 text-white font-semibold transition-all shadow text-[11px] flex items-center gap-1 cursor-pointer"
            >
              <span>Quay 1 Chu Trình</span>
            </button>
            <button
              @click="toggleContinuousSpin"
              :class="[
                'px-2 py-1 rounded-lg border text-[11px] font-medium transition-all cursor-pointer',
                isSpinning
                  ? 'bg-amber-600/30 border-amber-500/60 text-amber-300'
                  : 'bg-white/5 border-white/10 text-slate-300 hover:text-white hover:border-white/20'
              ]"
            >
              {{ isSpinning ? 'Dừng Tự Động' : 'Tự Động Quay' }}
            </button>
          </div>

          <!-- Speed Controls -->
          <div class="flex items-center gap-0.5 bg-white/5 p-0.5 rounded-lg border border-white/10">
            <button
              v-for="s in [0.5, 1.0, 2.0]"
              :key="s"
              @click="setSpeed(s)"
              :class="[
                'px-1.5 py-0.5 rounded text-[10px] font-mono transition-all cursor-pointer',
                currentSpeed === s
                  ? 'bg-cyan-600 text-white font-bold'
                  : 'text-slate-400 hover:text-slate-200'
              ]"
            >
              {{ s }}x
            </button>
          </div>
        </div>
      </div>

      <!-- Detail Card & Case Study (7 cols) -->
      <div class="lg:col-span-7 space-y-2.5">
        <!-- Active Node Deep Dive -->
        <div
          class="p-3 rounded-xl border transition-all duration-300 bg-[#0e1424]/60 backdrop-blur-sm"
          :class="[activeNodeObj.borderClass, activeNodeObj.bgClass]"
        >
          <div class="flex items-center justify-between mb-1.5">
            <div class="flex items-center gap-2">
              <span class="w-7 h-7 rounded-lg font-mono font-bold text-xs flex items-center justify-center border shrink-0" :style="{ backgroundColor: activeNodeObj.color + '20', borderColor: activeNodeObj.color, color: activeNodeObj.color }">{{ activeNodeObj.icon }}</span>
              <div>
                <h4 class="text-xs sm:text-sm font-display font-bold text-white flex items-center gap-2">
                  Giai Đoạn {{ currentActive + 1 }}: {{ activeNodeObj.title }}
                  <span class="text-[11px] font-normal text-slate-400">({{ activeNodeObj.subtitle }})</span>
                </h4>
                <div class="text-[10px] font-mono" :style="{ color: activeNodeObj.color }">
                  Chiến lược: {{ activeNodeObj.metric }}
                </div>
              </div>
            </div>
            <span class="text-[10px] px-2 py-0.5 rounded-full font-bold bg-white/10 text-white border border-white/20 font-mono">
              Bước {{ currentActive + 1 }}/4
            </span>
          </div>

          <p class="text-[11px] text-slate-300 leading-snug mb-2">
            {{ activeNodeObj.description }}
          </p>

          <div class="text-[11px] p-2 rounded-lg bg-black/40 border border-white/10 text-slate-300">
            <strong class="text-white text-[10px] uppercase font-mono block">Minh hoạ thực tế theo case study hiện tại:</strong>
            <p class="mt-0.5 text-slate-200 leading-tight">
              <span v-if="currentActive === 0">{{ currentCase.details.users }}</span>
              <span v-else-if="currentActive === 1">{{ currentCase.details.data }}</span>
              <span v-else-if="currentActive === 2">{{ currentCase.details.models }}</span>
              <span v-else>{{ currentCase.details.product }}</span>
            </p>
          </div>
        </div>

        <!-- Selected Case Study Card -->
        <div class="p-3 rounded-xl bg-[#0e1424]/60 backdrop-blur-sm border border-white/10">
          <div class="flex items-center justify-between mb-1.5">
            <div class="text-xs font-bold text-cyan-400 uppercase tracking-wider flex items-center gap-1">
              <span class="px-1.5 py-0.2 rounded text-[10px] font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30 uppercase font-mono mr-1">Case Study:</span>
              <span class="text-white">{{ currentCase.title }}</span>
            </div>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-950/60 text-cyan-300 border border-cyan-800/40">
              {{ currentCase.tag }}
            </span>
          </div>

          <blockquote class="italic text-[11px] text-slate-300 border-l-2 border-cyan-500 pl-2.5 my-1.5 leading-snug">
            "{{ currentCase.quote }}"
          </blockquote>

          <div class="grid grid-cols-2 gap-2 mt-2 pt-2 border-t border-white/10 text-[10px]">
            <div class="bg-white/5 p-2 rounded-lg border border-white/10">
              <span class="text-slate-400 block font-semibold">Tự Gia Tốc (Compounding):</span>
              <span class="text-slate-200">Mỗi vòng quay bánh đà tích lũy thêm dữ liệu biên mà đối thủ không thể sao chép.</span>
            </div>
            <div class="bg-white/5 p-2 rounded-lg border border-white/10">
              <span class="text-slate-400 block font-semibold">Hào Kinh Tế (Economic Moat):</span>
              <span class="text-slate-200">Chuyển từ cạnh tranh tính năng sang cạnh tranh tốc độ học và độ chính xác cá nhân hoá.</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.data-flywheel {
  contain: paint;
}
</style>
