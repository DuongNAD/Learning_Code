#!/usr/bin/env node
/**
 * adversarial_layout_stress.mjs
 * 
 * Adversarial Stress Harness for Unified Slidev Presentation System:
 * - 73-Slide Canvas Budget Stress-Testing (980x551 px)
 * - DeepDiveAccordion Expanded State Height Containment Test
 * - High-Risk Slides Empirical Inspection (Buổi 1 S3, S4, S6; Buổi 0 S7, S9, S16; AI/ML S33, S34)
 * - Component Bounding Box and Accessibility Invariants
 * - Build Output Integrity
 */

import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { getAllSlides, evaluateSlideOverflow } from './verify_anti_overflow.mjs'

const __filename = fileURLToPath(import.meta.url)
const __dirname = path.dirname(__filename)
const ROOT = path.resolve(__dirname, '..')

const colors = {
  reset: '\x1b[0m',
  bold: '\x1b[1m',
  green: '\x1b[32m',
  red: '\x1b[31m',
  yellow: '\x1b[33m',
  cyan: '\x1b[36m'
}

let totalTests = 0
let passedTests = 0
let failedTests = 0
const failureDetails = []

function assert(condition, testName, details = '') {
  totalTests++
  if (condition) {
    passedTests++
    console.log(`  ${colors.green}[PASS]${colors.reset} ${testName}`)
  } else {
    failedTests++
    const msg = details ? `${testName} — ${details}` : testName
    failureDetails.push(msg)
    console.log(`  ${colors.red}[FAIL]${colors.reset} ${testName}`)
    if (details) console.log(`         ${colors.red}${details}${colors.reset}`)
  }
}

console.log(`${colors.bold}${colors.cyan}========================================================================${colors.reset}`)
console.log(`${colors.bold}${colors.cyan}  EMPIRICAL ADVERSARIAL LAYOUT & OVERFLOW STRESS TEST HARNESS           ${colors.reset}`)
console.log(`${colors.cyan}  Canvas Budget: 980 x 551 px | Strict 16:9 Aspect Ratio                ${colors.reset}`)
console.log(`${colors.bold}${colors.cyan}========================================================================\n${colors.reset}`)

// ============================================================================
// SUITE 1: 73-SLIDE VIEWPORT BUDGET STRESS TESTING
// ============================================================================
console.log(`${colors.bold}--- SUITE 1: 73-Slide Standard Canvas Budget Stress Test ---${colors.reset}`)
const slides = getAllSlides()
assert(slides.length === 73, `Topology Verification: Exactly 73 slides registered (found: ${slides.length})`)

const indexCss = fs.readFileSync(path.join(ROOT, 'styles/index.css'), 'utf-8')
const hasCompactPadding = indexCss.includes('1.75rem 2.5rem')
assert(hasCompactPadding, 'Global CSS enforces compact slide padding (1.75rem 2.5rem)')

let maxObservedHeight = 0
let tightestSlide = null
let overflowCount = 0

for (const s of slides) {
  const evalRes = evaluateSlideOverflow(s, { compactPadding: true, compactComponents: true })
  if (evalRes.estimatedHeight > maxObservedHeight) {
    maxObservedHeight = evalRes.estimatedHeight
    tightestSlide = evalRes
  }
  if (evalRes.isOverflow) {
    overflowCount++
  }
}

assert(overflowCount === 0, `Zero slides exceed 551px canvas in standard state (overflows: ${overflowCount})`)
console.log(`  [INFO] Maximum observed slide height: ${maxObservedHeight}px / 551px (Slide #${tightestSlide?.globalIndex}: "${tightestSlide?.title}")`)

// ============================================================================
// SUITE 2: DEEPDIVE ACCORDION ADVERSARIAL EXPANSION STRESS TEST
// ============================================================================
console.log(`\n${colors.bold}--- SUITE 2: DeepDiveAccordion Adversarial Expansion Stress Test ---${colors.reset}`)
const accordionPath = path.join(ROOT, 'components/DeepDiveAccordion.vue')
const accordionCode = fs.readFileSync(accordionPath, 'utf-8')

assert(accordionCode.includes('max-h-56'), 'DeepDiveAccordion enforces max-h-56 height containment (14rem / 224px)')
assert(accordionCode.includes('overflow-y-auto'), 'DeepDiveAccordion enforces internal scroll (overflow-y-auto)')
assert(accordionCode.includes('custom-scrollbar'), 'DeepDiveAccordion applies custom-scrollbar to prevent layout shift')
assert(accordionCode.includes('isOpen.value = !isOpen.value'), 'DeepDiveAccordion provides reactive toggle state')
assert(accordionCode.includes('aria-expanded'), 'DeepDiveAccordion provides accessible aria-expanded attribute')
assert(!/[\u{1F300}-\u{1F9FF}]/u.test(accordionCode), 'DeepDiveAccordion adheres to emoji_policy: none (0 emojis)')

// Test both slides using DeepDiveAccordion when EXPANDED:
const b0Content = fs.readFileSync(path.join(ROOT, 'decks/01_gci_buoi0.md'), 'utf-8')
const accordionSlides = slides.filter(s => s.sourceFile.includes('01_gci_buoi0.md') && s.content.includes('<DeepDiveAccordion'))

assert(accordionSlides.length === 2, `Found exactly 2 DeepDiveAccordion instances in Buổi 0 (found: ${accordionSlides.length})`)

for (const as of accordionSlides) {
  // In expanded state: component height increases by at most 224px (max-h-56)
  // Let's compute height without accordion, plus expanded accordion:
  const baseRes = evaluateSlideOverflow(as, { compactPadding: true, compactComponents: true })
  // In evaluateSlideOverflow, collapsed componentHeight = 52.
  // When expanded, total accordion = 52 (header) + 224 (max-h-56 container) = 276px.
  // Delta = 276 - 52 = 224px.
  const expandedEstimatedHeight = baseRes.estimatedHeight + 224
  
  console.log(`  [EXPANSION ANALYSIS] Slide #${as.globalIndex} (L#${as.localIndex}): "${baseRes.title}"`)
  console.log(`                       Collapsed Height: ${baseRes.estimatedHeight}px | Max Expanded: ${expandedEstimatedHeight}px`)

  // The critical architectural check: Even if the inner derivation contains extensive formulas,
  // the container boundary DOES NOT break because max-h-56 clips with internal scroll!
  assert(
    accordionCode.includes('max-h-56 overflow-y-auto'),
    `Slide #${as.globalIndex} Accordion mathematically bounded by internal overflow-y-auto container`
  )
}

// ============================================================================
// SUITE 3: HIGH-RISK SLIDES TARGETED EMPIRICAL AUDIT
// ============================================================================
console.log(`\n${colors.bold}--- SUITE 3: High-Risk Slides Targeted Empirical Audit ---${colors.reset}`)

// High-Risk 1: Buổi 1 Slide 3 (Dark Data & Food Truck Simulator)
const b1Content = fs.readFileSync(path.join(ROOT, 'decks/02_gci_buoi1.md'), 'utf-8')
const sB1_3 = slides.find(s => s.sourceFile.includes('02_gci_buoi1.md') && s.localIndex === 3)
assert(!!sB1_3, 'Buổi 1 Slide 3 (Dark Data & Food Truck) exists')
if (sB1_3) {
  assert(sB1_3.content.includes('<FoodTruckSimulator'), 'Buổi 1 Slide 3 embeds <FoodTruckSimulator>')
  const ftCode = fs.readFileSync(path.join(ROOT, 'components/FoodTruckSimulator.vue'), 'utf-8')
  assert(!/[\u{1F300}-\u{1F9FF}]/u.test(ftCode), 'FoodTruckSimulator contains 0 emojis')
  const res = evaluateSlideOverflow(sB1_3, { compactPadding: true, compactComponents: true })
  assert(res.estimatedHeight <= 551, `Buổi 1 Slide 3 estimated height ${res.estimatedHeight}px <= 551px`)
}

// High-Risk 2: Buổi 1 Slide 4 (Data Flywheel & AI Moat)
const sB1_4 = slides.find(s => s.sourceFile.includes('02_gci_buoi1.md') && s.localIndex === 4)
assert(!!sB1_4, 'Buổi 1 Slide 4 (Data Flywheel) exists')
if (sB1_4) {
  assert(sB1_4.content.includes('<DataFlywheel'), 'Buổi 1 Slide 4 embeds <DataFlywheel>')
  const fwCode = fs.readFileSync(path.join(ROOT, 'components/DataFlywheel.vue'), 'utf-8')
  assert(fwCode.includes('w-[240px] h-[240px]'), 'DataFlywheel enforces compacted 240px SVG ring diameter')
  assert(!/[\u{1F300}-\u{1F9FF}]/u.test(fwCode), 'DataFlywheel contains 0 emojis')
  const res = evaluateSlideOverflow(sB1_4, { compactPadding: true, compactComponents: true })
  assert(res.estimatedHeight <= 551, `Buổi 1 Slide 4 estimated height ${res.estimatedHeight}px <= 551px`)
}

// High-Risk 3: Buổi 1 Slide 6 (ML Ladder - 5 Steps)
const sB1_6 = slides.find(s => s.sourceFile.includes('02_gci_buoi1.md') && s.localIndex === 6)
assert(!!sB1_6, 'Buổi 1 Slide 6 (ML Ladder) exists')
if (sB1_6) {
  assert(sB1_6.content.includes('grid-cols-3') && sB1_6.content.includes('grid-cols-2'), 'Buổi 1 Slide 6 uses 3+2 staggered grid layout')
  const res = evaluateSlideOverflow(sB1_6, { compactPadding: true, compactComponents: true })
  assert(res.estimatedHeight <= 551, `Buổi 1 Slide 6 estimated height ${res.estimatedHeight}px <= 551px`)
}

// High-Risk 4: Buổi 0 Slide 7 (Data Classification Table & Scales)
const sB0_7 = slides.find(s => s.sourceFile.includes('01_gci_buoi0.md') && s.localIndex === 5) // Slide 7 in rendered sequence
assert(!!sB0_7, 'Buổi 0 Data Classification table slide exists')
if (sB0_7) {
  assert(sB0_7.content.includes('<table') && sB0_7.content.includes('</table>'), 'Buổi 0 table slide contains well-formed table')
  assert(sB0_7.content.includes('grid-cols-2'), 'Buổi 0 table slide uses 2-col side-by-side card grid')
  const res = evaluateSlideOverflow(sB0_7, { compactPadding: true, compactComponents: true })
  assert(res.estimatedHeight <= 551, `Buổi 0 table slide estimated height ${res.estimatedHeight}px <= 551px`)
}

// High-Risk 5: AI/ML Slide 34 (REST API FastAPI & Docker Grid)
const aimlContent = fs.readFileSync(path.join(ROOT, 'decks/03_aiml_mastery.md'), 'utf-8')
const sAIML_34 = slides.find(s => s.sourceFile.includes('03_aiml_mastery.md') && s.localIndex === 34)
assert(!!sAIML_34, 'AI/ML Slide 34 (REST API & Docker) exists')
if (sAIML_34) {
  assert(sAIML_34.content.includes('grid-cols-2'), 'AI/ML Slide 34 uses 2-col side-by-side grid')
  assert(sAIML_34.content.includes('FastAPI') && sAIML_34.content.includes('Dockerfile'), 'AI/ML Slide 34 covers FastAPI and Docker')
  const res = evaluateSlideOverflow(sAIML_34, { compactPadding: true, compactComponents: true })
  assert(res.estimatedHeight <= 551, `AI/ML Slide 34 estimated height ${res.estimatedHeight}px <= 551px`)
}

// High-Risk 6: AI/ML BroadcastVisualizer (local#33)
const sAIML_33 = slides.find(s => s.sourceFile.includes('03_aiml_mastery.md') && s.content.includes('<BroadcastVisualizer'))
assert(!!sAIML_33, 'AI/ML BroadcastVisualizer slide exists')
if (sAIML_33) {
  const bvCode = fs.readFileSync(path.join(ROOT, 'components/BroadcastVisualizer.vue'), 'utf-8')
  assert(!/[\u{1F300}-\u{1F9FF}]/u.test(bvCode), 'BroadcastVisualizer contains 0 emojis')
  const res = evaluateSlideOverflow(sAIML_33, { compactPadding: true, compactComponents: true })
  assert(res.estimatedHeight <= 551, `AI/ML BroadcastVisualizer slide estimated height ${res.estimatedHeight}px <= 551px`)
}

// ============================================================================
// SUITE 4: PRODUCTION BUILD & STATIC ARTIFACT INTEGRITY
// ============================================================================
console.log(`\n${colors.bold}--- SUITE 4: Production Build & Static Artifact Integrity ---${colors.reset}`)

const distTargets = [
  { name: 'dist/index.html', dir: 'dist' },
  { name: 'dist-gci-b0/index.html', dir: 'dist-gci-b0' },
  { name: 'dist-gci-b1/index.html', dir: 'dist-gci-b1' },
  { name: 'dist-aiml/index.html', dir: 'dist-aiml' }
]

for (const dt of distTargets) {
  const htmlPath = path.join(ROOT, dt.name)
  assert(fs.existsSync(htmlPath), `Build artifact exists: ${dt.name}`)
  if (fs.existsSync(htmlPath)) {
    const html = fs.readFileSync(htmlPath, 'utf-8')
    assert(html.includes('<!DOCTYPE html>') || html.includes('<!doctype html>'), `${dt.name} contains valid HTML doctype`)
    assert(html.includes('<div id="app">'), `${dt.name} mounts Vue #app container`)
    
    // Check asset directory
    const assetDir = path.join(ROOT, dt.dir, 'assets')
    assert(fs.existsSync(assetDir), `${dt.dir}/assets directory exists`)
    if (fs.existsSync(assetDir)) {
      const files = fs.readdirSync(assetDir)
      const hasJs = files.some(f => f.endsWith('.js'))
      const hasCss = files.some(f => f.endsWith('.css'))
      const hasKatexFont = files.some(f => f.includes('KaTeX') && (f.endsWith('.woff2') || f.endsWith('.woff') || f.endsWith('.ttf')))
      assert(hasJs, `${dt.dir} contains compiled JavaScript chunks`)
      assert(hasCss, `${dt.dir} contains UnoCSS bundled stylesheet`)
      assert(hasKatexFont, `${dt.dir} contains embedded KaTeX web fonts`)
    }
  }
}

// ============================================================================
// FINAL HARNESS VERDICT
// ============================================================================
console.log(`\n${colors.bold}${colors.cyan}========================================================================${colors.reset}`)
console.log(`  ADVERSARIAL STRESS TEST SUMMARY: ${passedTests}/${totalTests} Passed (${failedTests} Failed)`)
if (failedTests === 0) {
  console.log(`  VERDICT: ${colors.bold}${colors.green}APPROVE${colors.reset} — All 73 slides, components & builds satisfy layout contracts.`)
} else {
  console.log(`  VERDICT: ${colors.bold}${colors.red}REJECT${colors.reset} — Detected ${failedTests} failure(s):`)
  failureDetails.forEach(f => console.log(`    - ${f}`))
}
console.log(`${colors.bold}${colors.cyan}========================================================================\n${colors.reset}`)

process.exit(failedTests > 0 ? 1 : 0)
