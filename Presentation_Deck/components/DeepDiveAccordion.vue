<script setup lang="ts">
import { ref, watch } from 'vue'

const props = withDefaults(
  defineProps<{
    title: string
    badge?: string
    defaultOpen?: boolean
  }>(),
  {
    badge: 'Deep Dive',
    defaultOpen: false
  }
)

const emit = defineEmits<{
  (e: 'toggle', isOpen: boolean): void
}>()

const isOpen = ref(props.defaultOpen)

watch(
  () => props.defaultOpen,
  (val) => {
    isOpen.value = val
  }
)

function toggle() {
  isOpen.value = !isOpen.value
  emit('toggle', isOpen.value)
}

function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Enter' || e.key === ' ') {
    e.preventDefault()
    toggle()
  }
}
</script>

<template>
  <div class="deep-dive-accordion w-full rounded-xl bg-[#111827]/80 backdrop-blur-md border border-white/10 transition-all duration-300 shadow-xl my-3 overflow-hidden select-none hover:border-white/20">
    <!-- Header Button -->
    <button
      type="button"
      @click="toggle"
      @keydown="onKeydown"
      :aria-expanded="isOpen"
      aria-controls="accordion-content-panel"
      class="w-full text-left p-3.5 sm:p-4 flex items-center justify-between gap-4 cursor-pointer focus:outline-none focus:bg-[#1e293b]/50 transition-colors"
      :class="isOpen ? 'bg-[#1e293b]/40 border-b border-white/10' : 'bg-transparent'"
    >
      <div class="flex items-center gap-3">
        <!-- Category Badge -->
        <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-gradient-to-r from-indigo-500/20 to-cyan-500/20 text-cyan-300 border border-cyan-500/30 flex items-center gap-1.5 shrink-0">
          <span class="w-1.5 h-1.5 rounded-full bg-cyan-400"></span>
          {{ badge }}
        </span>

        <!-- Proof / Topic Title -->
        <h4 class="text-sm sm:text-base font-display font-bold text-white tracking-tight flex items-center gap-2">
          {{ title }}
        </h4>
      </div>

      <!-- Action Indicator & Animated Rotating Chevron -->
      <div class="flex items-center gap-2.5 shrink-0">
        <span class="text-xs text-slate-400 font-medium hidden sm:inline-block">
          {{ isOpen ? 'Thu gọn' : 'Xem chứng minh' }}
        </span>
        <div
          class="w-7 h-7 sm:w-8 sm:h-8 rounded-lg bg-white/5 border border-white/10 flex items-center justify-center text-slate-300 transition-transform duration-300 shadow-sm"
          :class="{ 'rotate-180 bg-indigo-500/20 border-indigo-500/40 text-indigo-300': isOpen }"
        >
          <svg class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
          </svg>
        </div>
      </div>
    </button>

    <!-- Collapsible Content Panel with CSS Grid Animation -->
    <div
      id="accordion-content-panel"
      role="region"
      class="accordion-grid transition-all duration-300 ease-in-out"
      :class="isOpen ? 'grid-rows-[1fr] opacity-100' : 'grid-rows-[0fr] opacity-0'"
    >
      <div class="overflow-hidden">
        <div class="p-4 sm:p-5 text-xs sm:text-sm text-slate-300 leading-relaxed space-y-3 bg-[#111827]/60 border-t border-white/10 max-h-56 overflow-y-auto custom-scrollbar">
          <slot>
            <!-- Default proof fallback if no slot provided -->
            <div class="p-3.5 rounded-lg bg-[#0b0f19]/70 border border-white/10 text-xs text-slate-400">
              <p class="font-mono text-cyan-300 mb-2">Chứng minh toán học chi tiết (Mathematical Derivation):</p>
              <p>Nội dung công thức KaTeX hoặc diễn giải toán học chuyên sâu sẽ được nhúng vào đây thông qua default slot.</p>
            </div>
          </slot>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.accordion-grid {
  display: grid;
}
</style>
