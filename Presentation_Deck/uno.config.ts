import { defineConfig } from 'unocss'

export default defineConfig({
  shortcuts: {
    // Glassmorphism card utilities
    'card-glass': 'bg-[#111827]/80 backdrop-blur-md border border-white/10 rounded-xl shadow-xl',
    'card-glow': 'bg-[#111827]/90 backdrop-blur-md border border-[#6366f1]/40 rounded-xl shadow-[0_0_25px_rgba(99,102,241,0.15)] hover:shadow-[0_0_35px_rgba(99,102,241,0.3)] transition-all duration-300',
    'card-cyan': 'bg-[#111827]/90 backdrop-blur-md border border-[#06b6d4]/40 rounded-xl shadow-[0_0_25px_rgba(6,182,212,0.15)] hover:shadow-[0_0_35px_rgba(6,182,212,0.3)] transition-all duration-300',
    'card-emerald': 'bg-[#111827]/90 backdrop-blur-md border border-[#10b981]/40 rounded-xl shadow-[0_0_25px_rgba(16,185,129,0.15)] hover:shadow-[0_0_35px_rgba(16,185,129,0.3)] transition-all duration-300',
    'card-amber': 'bg-[#111827]/90 backdrop-blur-md border border-[#f59e0b]/40 rounded-xl shadow-[0_0_25px_rgba(245,158,11,0.15)] hover:shadow-[0_0_35px_rgba(245,158,11,0.3)] transition-all duration-300',
    'card-rose': 'bg-[#111827]/90 backdrop-blur-md border border-[#f43f5e]/40 rounded-xl shadow-[0_0_25px_rgba(244,63,94,0.15)] hover:shadow-[0_0_35px_rgba(244,63,94,0.3)] transition-all duration-300',
    
    // Status & category badges with hover glow micro-interactions
    'badge-indigo': 'px-2.5 py-0.5 rounded-full text-xs font-semibold bg-[#6366f1]/20 text-[#818cf8] border border-[#6366f1]/30 hover:border-[#6366f1]/60 hover:shadow-[0_0_12px_rgba(99,102,241,0.3)] transition-all duration-200 select-none',
    'badge-cyan': 'px-2.5 py-0.5 rounded-full text-xs font-semibold bg-[#06b6d4]/20 text-[#22d3ee] border border-[#06b6d4]/30 hover:border-[#06b6d4]/60 hover:shadow-[0_0_12px_rgba(6,182,212,0.3)] transition-all duration-200 select-none',
    'badge-emerald': 'px-2.5 py-0.5 rounded-full text-xs font-semibold bg-[#10b981]/20 text-[#34d399] border border-[#10b981]/30 hover:border-[#10b981]/60 hover:shadow-[0_0_12px_rgba(16,185,129,0.3)] transition-all duration-200 select-none',
    'badge-amber': 'px-2.5 py-0.5 rounded-full text-xs font-semibold bg-[#f59e0b]/20 text-[#fbbf24] border border-[#f59e0b]/30 hover:border-[#f59e0b]/60 hover:shadow-[0_0_12px_rgba(245,158,11,0.3)] transition-all duration-200 select-none',
    'badge-rose': 'px-2.5 py-0.5 rounded-full text-xs font-semibold bg-[#f43f5e]/20 text-[#fda4af] border border-[#f43f5e]/30 hover:border-[#f43f5e]/60 hover:shadow-[0_0_12px_rgba(244,63,94,0.3)] transition-all duration-200 select-none',
    
    // Interactive action buttons with hover glow transitions
    'btn-action': 'px-4 py-2 rounded-lg font-medium transition-all duration-200 cursor-pointer flex items-center gap-2 select-none hover:scale-[1.02] active:scale-[0.98]',
    'btn-indigo': 'px-4 py-2 rounded-lg font-medium bg-[#6366f1] hover:bg-[#4f46e5] text-white shadow-lg shadow-[#6366f1]/30 hover:shadow-[0_0_20px_rgba(99,102,241,0.4)] cursor-pointer transition-all duration-200 active:scale-[0.98]',
    'btn-cyan': 'px-4 py-2 rounded-lg font-medium bg-[#06b6d4] hover:bg-[#0891b2] text-white shadow-lg shadow-[#06b6d4]/30 hover:shadow-[0_0_20px_rgba(6,182,212,0.4)] cursor-pointer transition-all duration-200 active:scale-[0.98]',
    'btn-emerald': 'px-4 py-2 rounded-lg font-medium bg-[#10b981] hover:bg-[#059669] text-white shadow-lg shadow-[#10b981]/30 hover:shadow-[0_0_20px_rgba(16,185,129,0.4)] cursor-pointer transition-all duration-200 active:scale-[0.98]',
    'btn-outline': 'px-4 py-2 rounded-lg font-medium border border-[#374151] hover:border-[#6366f1] hover:text-[#818cf8] hover:shadow-[0_0_15px_rgba(99,102,241,0.25)] text-[#9ca3af] transition-all duration-200 cursor-pointer active:scale-[0.98]',

    // High-contrast gradient text shortcuts
    'gradient-text-indigo-cyan': 'bg-clip-text text-transparent bg-gradient-to-r from-[#6366f1] via-[#38bdf8] to-[#06b6d4]',
    'gradient-text-cyan-emerald': 'bg-clip-text text-transparent bg-gradient-to-r from-[#06b6d4] via-[#14b8a6] to-[#10b981]',
    'gradient-text-emerald-teal': 'bg-clip-text text-transparent bg-gradient-to-r from-[#10b981] via-[#14b8a6] to-[#06b6d4]',
    'gradient-text-amber-rose': 'bg-clip-text text-transparent bg-gradient-to-r from-[#f59e0b] via-[#f97316] to-[#f43f5e]',
    'gradient-text-indigo-pink': 'bg-clip-text text-transparent bg-gradient-to-r from-[#6366f1] via-[#a855f7] to-[#ec4899]',
  },
  theme: {
    colors: {
      deep: {
        bg: '#0b0f19',
        surface: '#111827',
        card: '#1f2937',
        border: '#374151',
      },
      accent: {
        indigo: '#6366f1',
        cyan: '#06b6d4',
        emerald: '#10b981',
        amber: '#f59e0b',
        rose: '#f43f5e',
      },
    },
    fontFamily: {
      sans: 'Plus Jakarta Sans, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
      display: 'Be Vietnam Pro, Plus Jakarta Sans, system-ui, sans-serif',
      mono: '"JetBrains Mono", "Fira Code", monospace',
    },
  },
})
