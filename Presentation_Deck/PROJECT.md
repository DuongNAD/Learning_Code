# Project: Unified Slidev Presentation System — Typography Overhaul & Deep-Tech Aesthetic Upgrade

## Architecture
The Unified Slidev Presentation System is a multi-deck educational presentation architecture built with:
- **Presentation Engine**: Slidev (v0.48.x) powered by Vite and Vue 3.
- **Styling & Design Tokens**: UnoCSS (`uno.config.ts`) and custom scoped CSS (`styles/index.css`).
- **Mathematical Typesetting**: KaTeX (163 equations: 100 inline, 63 block display).
- **Code Highlighting**: Shiki (31 code blocks with step line highlighting).
- **Interactive Widgets**: 6 reactive Vue 3 components in `components/`.
- **Presentation Modules**:
  * Root Master Portal: `slides.md` (2 slides) importing 3 sub-decks via `src: ./decks/*.md`.
  * Deck 1: GCI Buổi 0 Preparatory Course (`decks/01_gci_buoi0.md` — 26 slides).
  * Deck 2: GCI Buổi 1 Orientation & Economics (`decks/02_gci_buoi1.md` — 8 slides).
  * Deck 3: AI & Data Science Mastery (`decks/03_aiml_mastery.md` — 37 slides).
  * Standalone Entrypoints: `slides-gci-b0.md`, `slides-gci-b1.md`, `slides-aiml.md`.
  * Total Slides: Exactly 73 slides in 16:9 canvas ($980 \times 551$ px).

## Feature Inventory
| # | Feature | Description | Milestone | Source |
|---|---------|-------------|-----------|--------|
| F1 | Typography Overhaul & Vietnamese Font Fix | Replace Inter/system fonts with Be Vietnam Pro (display/headings), Plus Jakarta Sans (body), JetBrains Mono (code/math). Configure frontmatter `fonts:`, Google Fonts imports, font-family fallbacks, and fix Vietnamese diacritic clipping/mismatches in text and KaTeX. | M1 | Survey (Explorer 1 & 3) |
| F2 | Deep-Tech Vercel / Apple Keynote Aesthetic | Upgrade design tokens in `uno.config.ts` and `styles/index.css`: specular borders (`border-white/10`), glassmorphic cards (`card-glass`), gradient text utilities (`emerald-to-teal`, `amber-to-rose`, `indigo-to-cyan`), card color variants (`card-amber`, `card-rose`), and badge/button hover glow micro-interactions. | M1 | Survey (Explorer 1) |
| F3 | 73-Slide Layout & Anti-Overflow Optimization | Eliminate vertical scrollbars, text clipping, and collisions across all 73 slides. Apply compact padding, heading margins, KaTeX display margins, line heights, and slide-by-slide multi-column tuning per Explorer 2 audit. | M3 | Survey (Explorer 2) |
| F4 | Vue 3 Interactive Components Upgrade | Harmonize all 6 components (`BroadcastVisualizer`, `LossCurveExplorer`, `InteractiveQuiz`, `FoodTruckSimulator`, `DataFlywheel`, `DeepDiveAccordion`) with specular glassmorphic cards, compact dimensions, internal scroll containment (`max-h-56` on accordion), and strip all 21 emojis per `emoji_policy: none`. | M2 | Survey (Explorer 3) |
| F5 | Math Equation & Shiki Code Polish | Polish all 163 KaTeX equations and 31 Shiki code blocks. Apply `.katex .text` font styling for Vietnamese words, compress block margins, and style Shiki code containers with subtle specular borders. | M2 | Survey (Explorer 3 & 1) |
| F6 | Comprehensive E2E Testing Suite & Build Verification | Expand 4-Tier test suite to validate fonts, glassmorphic tokens, 0 emojis, layout overflow bounds across all 73 slides, component contracts, and ensure all 4 build targets (`build`, `build:gci-b0`, `build:gci-b1`, `build:aiml`) exit code 0. | M4 / E2E Track | Survey (Explorer 3) |

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| M1 | Typography Foundation & Design Tokens | `styles/index.css`, `uno.config.ts`, `slides.md`, `slides-gci-b0.md`, `slides-gci-b1.md`, `slides-aiml.md` (frontmatter `fonts:`, `@import`, tokens, global CSS compacting) | none | DONE |
| M2 | Vue Components & Math Polish | `components/*.vue` (all 6 components), emoji removal, height containment, `.katex .text` integration | M1 | DONE |
| M3 | 73-Slide Layout & Anti-Overflow Optimization | `decks/01_gci_buoi0.md` (26 slides), `decks/02_gci_buoi1.md` (8 slides), `decks/03_aiml_mastery.md` (37 slides), `slides.md` (2 slides) | M1 | DONE |
| M4 | Final Milestone: 100% E2E Pass & Adversarial Hardening | Full regression pass on all 4 build targets, all E2E test tiers passing, adversarial gap hardening | M1, M2, M3, TEST_READY | DONE |

## Interface Contracts

### M1 ↔ M2, M3 (Design Tokens & CSS Contract)
- **Typography Classes**:
  * Headings (`h1, h2, h3, h4`, `font-display`): `'Be Vietnam Pro', 'Plus Jakarta Sans', system-ui, sans-serif`
  * Body (`font-sans`, default text): `'Plus Jakarta Sans', system-ui, -apple-system, sans-serif`
  * Code & Math (`code, pre, kbd`, `font-mono`): `'JetBrains Mono', 'Fira Code', monospace`
  * KaTeX Vietnamese Text (`.slidev-layout .katex .text`): `'Plus Jakarta Sans', system-ui, sans-serif`
- **Card Tokens**:
  * `.card-glass`: `bg-[#111827]/80 backdrop-blur-md border border-white/10 rounded-xl shadow-xl`
  * Specular highlights: `border-white/10`, `hover:border-white/20`, subtle box-shadows.
- **Gradient Text**:
  * `.gradient-text-indigo-cyan`: `from-indigo-400 via-sky-300 to-cyan-400`
  * `.gradient-text-cyan-emerald`: `from-cyan-400 via-teal-300 to-emerald-400`
  * `.gradient-text-emerald-teal`: `from-emerald-400 to-teal-300`
  * `.gradient-text-amber-rose`: `from-amber-400 via-orange-400 to-rose-400`
- **Global Vertical Budget Clearances (Tier A Global CSS)**:
  * `.slidev-layout`: `padding: 1.75rem 2.5rem`
  * `.slidev-layout h1`: `margin-bottom: 0.35rem`
  * `.katex-display`: `margin: 0.35rem 0 !important`
  * Code blocks: `font-size: 0.75rem`, `line-height: 1.35`

### M2 ↔ M3 (Component Geometry Contract)
- `DeepDiveAccordion.vue`: Panel container MUST enforce `max-h-56 overflow-y-auto` so expanded mathematical derivations never cause slide overflow.
- `FoodTruckSimulator.vue`: Compact vertical height $\le 360\text{ px}$. Slide 6 of `decks/02_gci_buoi1.md` must not double-stack heavy static cards above it.
- `DataFlywheel.vue`: SVG ring diameter compacted to $240\text{ px}$ (height $\le 380\text{ px}$). Slide 7 of `decks/02_gci_buoi1.md` must fit in standard canvas.
- Emoji Policy: Exactly zero emojis in component templates and slide decks (`emoji_policy: none`). Replace with text badges or Carbon SVG icons.

## Code Layout
- `styles/index.css`: Global styles, font imports, KaTeX styling, gradient utilities, custom scrollbar.
- `uno.config.ts`: UnoCSS presets, shortcuts (`card-glass`, badges, buttons, gradients), font families.
- `components/`:
  * `BroadcastVisualizer.vue`: NumPy broadcasting interactive visualizer.
  * `LossCurveExplorer.vue`: Interactive loss landscape & gradient descent widget.
  * `InteractiveQuiz.vue`: Interactive multiple-choice checkpoint widget.
  * `FoodTruckSimulator.vue`: Interactive economics & marginal profit simulator.
  * `DataFlywheel.vue`: Interactive business flywheel SVG node loop.
  * `DeepDiveAccordion.vue`: Collapsible mathematical proof container.
- `decks/`:
  * `01_gci_buoi0.md`: GCI Preparatory deck (26 slides).
  * `02_gci_buoi1.md`: GCI Orientation deck (8 slides).
  * `03_aiml_mastery.md`: AI/ML Mastery curriculum (37 slides).
- `slides.md`: Master Presentation Hub entrypoint (2 slides + 3 imports).
- `slides-gci-b0.md`, `slides-gci-b1.md`, `slides-aiml.md`: Standalone entrypoints.
- `tests/`: Automated test suite and validation scripts.
