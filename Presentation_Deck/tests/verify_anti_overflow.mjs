import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const __filename = fileURLToPath(import.meta.url)
const __dirname = path.dirname(__filename)
const ROOT = path.resolve(__dirname, '..')

export function parseSlidevSlides(markdown) {
  const lines = markdown.split(/\r?\n/)
  const slides = []
  let i = 0

  if (lines[0]?.trim() === '---') {
    let fmEnd = -1
    for (let j = 1; j < lines.length; j++) {
      if (lines[j].trim() === '---') {
        fmEnd = j
        break
      }
    }
    if (fmEnd !== -1) {
      let nextStart = lines.length
      for (let j = fmEnd + 1; j < lines.length; j++) {
        if (lines[j].trim() === '---') {
          nextStart = j
          break
        }
      }
      slides.push(lines.slice(0, nextStart).join('\n'))
      i = nextStart
    }
  } else {
    const firstSep = lines.findIndex(l => l.trim() === '---')
    if (firstSep === -1) {
      return [markdown.trim()]
    }
    slides.push(lines.slice(0, firstSep).join('\n').trim())
    i = firstSep
  }

  while (i < lines.length) {
    if (lines[i].trim() !== '---') {
      i++
      continue
    }
    let hasSecondSeparator = false
    let secondSeparatorIndex = -1

    for (let j = i + 1; j < lines.length; j++) {
      if (lines[j].trim() === '---') {
        const blockLines = lines.slice(i + 1, j)
        const hasContent = blockLines.some(l => l.trim().length > 0)
        const isYaml = hasContent && blockLines.every(line => {
          const trimmed = line.trim()
          return trimmed === '' || trimmed.startsWith('#') || /^[a-zA-Z0-9_-]+:/.test(trimmed) || /^\s+/.test(line)
        })
        if (isYaml) {
          hasSecondSeparator = true
          secondSeparatorIndex = j
        }
        break
      }
    }

    let nextSlideIndex = lines.length
    const searchStart = hasSecondSeparator ? secondSeparatorIndex + 1 : i + 1
    for (let j = searchStart; j < lines.length; j++) {
      if (lines[j].trim() === '---') {
        nextSlideIndex = j
        break
      }
    }

    const text = lines.slice(i, nextSlideIndex).join('\n').trim()
    if (text.length > 0 && text !== '---') {
      slides.push(text)
    }
    i = nextSlideIndex
  }

  return slides
}

export function getAllSlides() {
  const masterContent = fs.readFileSync(path.join(ROOT, 'slides.md'), 'utf-8')
  const b0Content = fs.readFileSync(path.join(ROOT, 'decks/01_gci_buoi0.md'), 'utf-8')
  const b1Content = fs.readFileSync(path.join(ROOT, 'decks/02_gci_buoi1.md'), 'utf-8')
  const aimlContent = fs.readFileSync(path.join(ROOT, 'decks/03_aiml_mastery.md'), 'utf-8')

  // Filter out the 3 src: inclusion slides from master slides.md to get portal slides only
  const masterAll = parseSlidevSlides(masterContent)
  const masterPortal = masterAll.filter(s => !s.match(/src:\s*\.\/decks\//))

  const b0Slides = parseSlidevSlides(b0Content)
  const b1Slides = parseSlidevSlides(b1Content)
  const aimlSlides = parseSlidevSlides(aimlContent)

  const slides = []
  let globalIndex = 1

  for (let i = 0; i < masterPortal.length; i++) {
    slides.push({
      globalIndex: globalIndex++,
      sourceFile: 'slides.md',
      localIndex: i + 1,
      content: masterPortal[i]
    })
  }

  for (let i = 0; i < b0Slides.length; i++) {
    slides.push({
      globalIndex: globalIndex++,
      sourceFile: 'decks/01_gci_buoi0.md',
      localIndex: i + 1,
      content: b0Slides[i]
    })
  }

  for (let i = 0; i < b1Slides.length; i++) {
    slides.push({
      globalIndex: globalIndex++,
      sourceFile: 'decks/02_gci_buoi1.md',
      localIndex: i + 1,
      content: b1Slides[i]
    })
  }

  for (let i = 0; i < aimlSlides.length; i++) {
    slides.push({
      globalIndex: globalIndex++,
      sourceFile: 'decks/03_aiml_mastery.md',
      localIndex: i + 1,
      content: aimlSlides[i]
    })
  }

  return slides
}

export function evaluateSlideOverflow(slide, cssRules = {}) {
  const content = slide.content
  const lines = content.split(/\r?\n/)
  
  // Extract Title
  let title = 'Untitled'
  for (const line of lines) {
    const trimmed = line.trim()
    if (trimmed.startsWith('# ')) {
      title = trimmed.replace('# ', '').replace(/<[^>]+>/g, '').trim()
      break
    }
  }

  // Check if cover layout
  const isCover = content.includes('layout: cover') || content.includes('layout: intro')

  // Base canvas and padding
  const canvasHeight = 551
  const isCompactPadding = cssRules.compactPadding || false
  const slidePadding = isCompactPadding ? 40 : 72
  const headerMargin = isCompactPadding ? 18 : 44

  let estimatedHeight = slidePadding + headerMargin

  // Analyze components
  let componentHeight = 0
  let detectedComponent = null
  if (content.includes('<FoodTruckSimulator')) {
    detectedComponent = 'FoodTruckSimulator'
    componentHeight = cssRules.compactComponents ? 340 : 440
  } else if (content.includes('<DataFlywheel')) {
    detectedComponent = 'DataFlywheel'
    componentHeight = cssRules.compactComponents ? 360 : 470
  } else if (content.includes('<BroadcastVisualizer')) {
    detectedComponent = 'BroadcastVisualizer'
    componentHeight = cssRules.compactComponents ? 350 : 440
  } else if (content.includes('<LossCurveExplorer')) {
    detectedComponent = 'LossCurveExplorer'
    componentHeight = cssRules.compactComponents ? 310 : 360
  } else if (content.includes('<InteractiveQuiz')) {
    detectedComponent = 'InteractiveQuiz'
    componentHeight = cssRules.compactComponents ? 280 : 340
  } else if (content.includes('<DeepDiveAccordion')) {
    detectedComponent = 'DeepDiveAccordion'
    // Collapsed height vs expanded
    componentHeight = 52
  }

  // Count code blocks
  const codeBlocks = content.match(/```[^\r\n]*\r?\n([\s\S]*?)```/g) || []
  let codeHeight = 0
  for (const cb of codeBlocks) {
    const cbLines = cb.split(/\r?\n/).length - 2
    codeHeight += (cbLines * (isCompactPadding ? 15 : 18)) + 28
  }

  // Count display math blocks
  const displayMathBlocks = content.match(/\$\$[\s\S]*?\$\$/g) || []
  const mathHeight = displayMathBlocks.length * (isCompactPadding ? 28 : 44)

  // Multi-column cards analysis
  const hasGrid2 = content.includes('grid-cols-2')
  const hasGrid3 = content.includes('grid-cols-3')
  const hasGrid4 = content.includes('grid-cols-4')
  const hasGrid5 = content.includes('grid-cols-5')

  let columnDivisor = 1
  if (hasGrid5) columnDivisor = 5
  else if (hasGrid4) columnDivisor = 4
  else if (hasGrid3) columnDivisor = 3
  else if (hasGrid2) columnDivisor = 2

  // Strip frontmatter, code blocks, display math, and tags to estimate text lines
  let textBody = content
    .replace(/^---[\s\S]*?---/m, '')
    .replace(/```[\s\S]*?```/g, '')
    .replace(/\$\$[\s\S]*?\$\$/g, '')
    .replace(/<[^>]+>/g, '')

  const textLines = textBody.split(/\r?\n/).filter(l => l.trim().length > 0 && !l.trim().startsWith('#'))
  const effectiveTextLines = Math.ceil(textLines.length / columnDivisor)
  const textHeight = effectiveTextLines * (isCompactPadding ? 16 : 21)

  // Card padding overhead if cards present
  const cardCount = (content.match(/card-glass|card-compact|glass-card/g) || []).length
  const cardOverhead = Math.min(cardCount, 2) * (isCompactPadding ? 20 : 36)

  estimatedHeight += componentHeight + codeHeight + mathHeight + textHeight + cardOverhead

  if (isCover) {
    estimatedHeight = Math.min(estimatedHeight, 380)
  }

  const overflowPx = Math.max(0, estimatedHeight - canvasHeight)
  const isOverflow = overflowPx > 0

  return {
    globalIndex: slide.globalIndex,
    sourceFile: slide.sourceFile,
    localIndex: slide.localIndex,
    title,
    estimatedHeight: Math.round(estimatedHeight),
    canvasHeight,
    overflowPx: Math.round(overflowPx),
    isOverflow,
    detectedComponent,
    codeBlocksCount: codeBlocks.length,
    displayMathCount: displayMathBlocks.length,
    columnDivisor
  }
}

// Standalone execution
if (process.argv[1] && process.argv[1].endsWith('verify_anti_overflow.mjs')) {
  const indexCss = fs.existsSync(path.join(ROOT, 'styles/index.css')) ? fs.readFileSync(path.join(ROOT, 'styles/index.css'), 'utf-8') : ''
  const isCompact = indexCss.includes('1.75rem 2.5rem') || indexCss.includes('py-5')

  const slides = getAllSlides()
  console.log('========================================================================')
  console.log(`  73-SLIDE AUTOMATED ANTI-OVERFLOW CANVAS SCANNER (${slides.length} SLIDES)`)
  console.log(`  Canvas Budget: 980x551 px | Compact Mode: ${isCompact}`)
  console.log('========================================================================\n')

  let overflowCount = 0
  for (const s of slides) {
    const res = evaluateSlideOverflow(s, { compactPadding: isCompact, compactComponents: isCompact })
    if (res.isOverflow) {
      overflowCount++
      console.log(`  [OVERFLOW] Slide #${res.globalIndex.toString().padStart(2, ' ')} (${res.sourceFile} L#${res.localIndex}): "${res.title.substring(0, 38)}"`)
      console.log(`             Height: ${res.estimatedHeight}px / 551px (+${res.overflowPx}px overflow) | Comp: ${res.detectedComponent || 'None'} | Math: ${res.displayMathCount} | Code: ${res.codeBlocksCount}`)
    }
  }

  console.log('\n========================================================================')
  console.log(`  SCAN COMPLETE: ${slides.length - overflowCount}/${slides.length} slides fit within 551px.`)
  if (overflowCount > 0) {
    console.log(`  WARNING: ${overflowCount} slides require layout optimization (M3 scope).`)
  } else {
    console.log('  SUCCESS: 100% of slides fit cleanly inside canvas.')
  }
  console.log('========================================================================\n')
}
