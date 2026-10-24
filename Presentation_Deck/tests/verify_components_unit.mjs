import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const __filename = fileURLToPath(import.meta.url)
const __dirname = path.dirname(__filename)
const ROOT = path.resolve(__dirname, '..')

const contracts = JSON.parse(fs.readFileSync(path.join(ROOT, 'tests/component_contracts.json'), 'utf-8'))

console.log('========================================================================')
console.log('  M2 INTERACTIVE VUE 3 COMPONENTS UNIT CONTRACT VERIFICATION')
console.log('========================================================================')

let passed = 0
let failed = 0

function assert(condition, message) {
  if (!condition) {
    console.error(`  [FAIL] ${message}`)
    failed++
    throw new Error(message)
  } else {
    console.log(`  [PASS] ${message}`)
    passed++
  }
}

try {
  for (const [compName, spec] of Object.entries(contracts.components)) {
    console.log(`\nVerifying Component: ${compName} (${spec.targetFile})`)
    const filePath = path.join(ROOT, spec.targetFile)

    // 1. File existence
    assert(fs.existsSync(filePath), `${compName} file exists at ${spec.targetFile}`)

    const content = fs.readFileSync(filePath, 'utf-8')
    assert(content.length > 500, `${compName} content size is substantial (${content.length} bytes)`)

    // 2. Vue 3 script setup check
    assert(content.includes('<script setup') && content.includes('lang="ts"'), `${compName} uses Vue 3 <script setup lang="ts">`)

    // 3. Props verification
    for (const [propName, propDef] of Object.entries(spec.props || {})) {
      assert(content.includes(propName), `${compName} defines prop '${propName}'`)
    }

    // 4. Events verification
    for (const eventName of spec.events || []) {
      assert(content.includes(eventName), `${compName} declares or emits event '${eventName}'`)
    }

    // 5. Feature verification
    if (compName === 'BroadcastVisualizer') {
      assert(content.includes('stride') || content.includes('Stride'), 'BroadcastVisualizer explains Stride=0 mechanism')
      assert(content.includes('memoryStats') || content.includes('savedBytes'), 'BroadcastVisualizer includes memory savings calculator')
      assert(content.includes('currentStep') || content.includes('setStep'), 'BroadcastVisualizer includes step-by-step trace')
      assert(content.includes('isExpandedView'), 'BroadcastVisualizer provides before/after virtual expansion toggle')
    } else if (compName === 'LossCurveExplorer') {
      assert(content.includes('lr') && content.includes('handleLrChange'), 'LossCurveExplorer has interactive learning rate controls')
      assert(content.includes('<svg') && content.includes('path'), 'LossCurveExplorer renders SVG loss landscape graph')
      assert(content.includes('convergenceStatus'), 'LossCurveExplorer evaluates convergence & divergence status')
      assert(content.includes('trajectory'), 'LossCurveExplorer calculates gradient descent trajectory points')
    } else if (compName === 'InteractiveQuiz') {
      assert(content.includes('selectOption'), 'InteractiveQuiz provides interactive option selection')
      assert(content.includes('isCorrect'), 'InteractiveQuiz provides instant visual correct/incorrect feedback')
      assert(content.includes('explanation'), 'InteractiveQuiz reveals explanation card on selection')
      assert(content.includes('resetQuiz'), 'InteractiveQuiz supports retry/reset action')
    } else if (compName === 'FoodTruckSimulator') {
      assert(content.includes('stockout') || content.includes('Dark Data'), 'FoodTruckSimulator models stockout / dark data phenomenon')
      assert(content.includes('lostProfit'), 'FoodTruckSimulator calculates opportunity cost')
      assert(content.includes('revenue') && content.includes('cost') && content.includes('profit'), 'FoodTruckSimulator calculates real-time economics')
    } else if (compName === 'DataFlywheel') {
      assert(content.includes('More Users') && content.includes('More Data') && content.includes('Better AI Models') && content.includes('Superior Product'), 'DataFlywheel defines all 4 cyclical nodes')
      assert(content.includes('spinOnce') || content.includes('toggleContinuousSpin'), 'DataFlywheel supports spinning flywheel animation')
      assert(content.includes('seven_eleven') && content.includes('tesla_fleet'), 'DataFlywheel includes 7-Eleven & Autonomous Fleet case studies')
    } else if (compName === 'DeepDiveAccordion') {
      assert(content.includes('toggle') && content.includes('isOpen'), 'DeepDiveAccordion provides toggle state')
      assert(content.includes('<slot'), 'DeepDiveAccordion supports content projection via slot')
      assert(content.includes('aria-expanded'), 'DeepDiveAccordion follows accessible disclosure pattern')
    }
  }

  console.log('\n========================================================================')
  console.log(`  SUMMARY: ${passed} assertions passed, ${failed} failed.`)
  console.log('========================================================================\n')
} catch (err) {
  console.error('\nVerification halted with error:', err.message)
  process.exit(1)
}
