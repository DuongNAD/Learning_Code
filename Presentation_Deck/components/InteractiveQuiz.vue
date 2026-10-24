<script setup lang="ts">
import { ref, computed } from 'vue'

const props = withDefaults(
  defineProps<{
    question: string
    options: string[]
    answer: number
    explanation: string
    badge?: string
  }>(),
  {
    badge: 'Kiểm Tra Nhanh'
  }
)

const emit = defineEmits<{
  (e: 'select', payload: { index: number; isCorrect: boolean; answer: number }): void
  (e: 'complete', payload: { answer: number; selected: number; isCorrect: boolean; attempts: number }): void
}>()

const selectedIndex = ref<number | null>(null)
const isAnswered = ref(false)
const attempts = ref(0)
const hasCompleted = ref(false)

const isCorrect = computed(() => {
  return selectedIndex.value !== null && selectedIndex.value === props.answer
})

function selectOption(index: number) {
  if (isAnswered.value && isCorrect.value) return // Already solved correctly

  selectedIndex.value = index
  isAnswered.value = true
  attempts.value++

  const correct = index === props.answer
  emit('select', { index, isCorrect: correct, answer: props.answer })

  if (!hasCompleted.value) {
    hasCompleted.value = true
    emit('complete', {
      answer: props.answer,
      selected: index,
      isCorrect: correct,
      attempts: attempts.value
    })
  }
}

function handleKeydown(e: KeyboardEvent, index: number) {
  if (e.key === 'Enter' || e.key === ' ') {
    e.preventDefault()
    selectOption(index)
  }
}

function resetQuiz() {
  selectedIndex.value = null
  isAnswered.value = false
}

const optionLetters = ['A', 'B', 'C', 'D', 'E', 'F']
</script>

<template>
  <div class="interactive-quiz w-full rounded-xl bg-[#111827]/80 backdrop-blur-md border border-white/10 p-4 sm:p-5 shadow-xl text-slate-100 font-sans my-3 select-none">
    <!-- Header with badge & attempts counter -->
    <div class="flex items-center justify-between pb-2.5 mb-3 border-b border-white/10">
      <div class="flex items-center gap-2">
        <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 flex items-center gap-1.5">
          <span class="w-1.5 h-1.5 rounded-full bg-indigo-400"></span>
          {{ badge }}
        </span>
        <span v-if="isAnswered" :class="[
          'px-2 py-0.5 rounded-full text-[11px] font-bold border flex items-center gap-1',
          isCorrect
            ? 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40'
            : 'bg-rose-500/20 text-rose-300 border-rose-500/40'
        ]">
          <span>{{ isCorrect ? '✓ Chính xác' : '✗ Chưa chính xác' }}</span>
        </span>
      </div>

      <div class="flex items-center gap-3 text-xs text-slate-400">
        <span v-if="attempts > 0" class="font-mono">
          Số lần thử: <strong class="text-slate-200">{{ attempts }}</strong>
        </span>
        <button
          v-if="isAnswered && !isCorrect"
          @click="resetQuiz"
          class="px-2.5 py-1 rounded-lg bg-white/10 hover:bg-white/20 border border-white/10 text-slate-300 hover:text-white transition-all text-xs font-medium cursor-pointer"
        >
          Thử Lại
        </button>
      </div>
    </div>

    <!-- Question Title -->
    <h4 class="text-sm sm:text-base font-display font-semibold text-white leading-relaxed mb-3.5">
      {{ question }}
    </h4>

    <!-- Options List -->
    <div
      class="grid grid-cols-1 gap-2 mb-3.5"
      role="radiogroup"
      :aria-label="question"
    >
      <button
        v-for="(option, idx) in options"
        :key="idx"
        type="button"
        role="radio"
        :aria-checked="selectedIndex === idx"
        tabindex="0"
        @click="selectOption(idx)"
        @keydown="handleKeydown($event, idx)"
        :class="[
          'w-full text-left p-2.5 sm:p-3 rounded-xl border text-xs sm:text-sm font-medium transition-all duration-200 flex items-center justify-between cursor-pointer focus:outline-none focus:ring-2 focus:ring-indigo-500/50',
          // Normal state
          !isAnswered
            ? 'bg-[#1e293b]/40 border-white/10 hover:border-white/20 hover:bg-[#1e293b]/70 text-slate-200'
            // Correct answer chosen
            : isAnswered && idx === answer && selectedIndex === idx
            ? 'bg-emerald-950/70 border-emerald-500 text-emerald-200 shadow-[0_0_20px_rgba(16,185,129,0.2)]'
            // Wrong answer chosen
            : isAnswered && selectedIndex === idx && idx !== answer
            ? 'bg-rose-950/70 border-rose-500 text-rose-200 shadow-[0_0_20px_rgba(244,63,94,0.2)]'
            // Reveal correct answer if wrong answer was chosen
            : isAnswered && idx === answer
            ? 'bg-emerald-950/40 border-emerald-500/60 text-emerald-300/90'
            // Other options
            : 'bg-[#0f1626]/40 border-white/5 text-slate-500'
        ]"
      >
        <div class="flex items-center gap-3">
          <span :class="[
            'w-6 h-6 rounded-lg text-xs font-mono font-bold flex items-center justify-center shrink-0 border transition-colors',
            !isAnswered
              ? 'bg-white/5 border-white/10 text-slate-300'
              : idx === answer
              ? 'bg-emerald-600 border-emerald-400 text-white'
              : selectedIndex === idx
              ? 'bg-rose-600 border-rose-400 text-white'
              : 'bg-white/5 border-white/5 text-slate-500'
          ]">
            {{ optionLetters[idx] || (idx + 1) }}
          </span>
          <span class="leading-normal">{{ option }}</span>
        </div>

        <!-- Status Icon -->
        <div v-if="isAnswered" class="shrink-0 ml-3 font-bold text-sm">
          <span v-if="idx === answer" class="text-emerald-400">✓</span>
          <span v-else-if="selectedIndex === idx" class="text-rose-400">✗</span>
        </div>
      </button>
    </div>

    <!-- Explanation Box (Revealed upon answering) -->
    <div
      v-if="isAnswered"
      :class="[
        'p-3.5 rounded-xl border text-xs leading-relaxed transition-all duration-300 backdrop-blur-sm',
        isCorrect
          ? 'bg-emerald-950/40 border-emerald-500/40 text-emerald-200/90 shadow-[0_0_15px_rgba(16,185,129,0.1)]'
          : 'bg-indigo-950/40 border-indigo-500/40 text-indigo-200/90 shadow-[0_0_15px_rgba(99,102,241,0.1)]'
      ]"
    >
      <div class="flex items-center justify-between mb-1.5 font-bold uppercase tracking-wider text-[11px]">
        <div class="flex items-center gap-1.5" :class="isCorrect ? 'text-emerald-400' : 'text-indigo-400'">
          <span class="px-1.5 py-0.5 rounded text-[10px] font-bold bg-white/10 border border-white/20 font-mono">GIẢI THÍCH</span>
          <span class="font-bold">Chi Tiết</span>
        </div>
        <span class="text-slate-400 text-[10px] lowercase font-normal">
          Đáp án đúng: <strong>{{ optionLetters[answer] || (answer + 1) }}</strong>
        </span>
      </div>
      <p class="text-slate-300">
        {{ explanation }}
      </p>
    </div>
  </div>
</template>

<style scoped>
.interactive-quiz button {
  touch-action: manipulation;
}
</style>
