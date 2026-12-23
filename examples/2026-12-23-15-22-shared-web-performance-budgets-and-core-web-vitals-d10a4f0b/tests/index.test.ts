import { BudgetTracker, Budget, Asset } from '../src/index'

describe('BudgetTracker deterministic tests', () => {
  const caps: Budget = { transferSizeKB: 500, cpuTimeMs: 2000, layoutShift: 0.1 }
  const assets: Asset[] = [
    { name: 'HTML', transferSizeKB: 50, cpuTimeMs: 100, layoutShift: 0 },
    { name: 'CSS', transferSizeKB: 30, cpuTimeMs: 80, layoutShift: 0 },
    { name: 'SmallImage', transferSizeKB: 20, cpuTimeMs: 30, layoutShift: 0 },
    { name: 'LargeImage', transferSizeKB: 150, cpuTimeMs: 200, layoutShift: 0.02 },
    { name: 'HeroComponent', transferSizeKB: 70, cpuTimeMs: 300, layoutShift: 0.03 },
  ]

  test('passes when total usage is within caps', () => {
    const tracker = new BudgetTracker(caps)
    assets.forEach(a => tracker.addAsset(a))
    expect(tracker.isWithinBudget()).toBe(true)
    expect(tracker.getUsage()).toEqual({
      transferSizeKB: 320,
      cpuTimeMs: 710,
      layoutShift: 0.05,
    })
  })

  test('fails when an asset exceeds the transfer size cap', () => {
    const tracker = new BudgetTracker(caps)
    assets.forEach(a => tracker.addAsset(a))
    // Add a heavy asset that pushes transferSize over the cap
    tracker.addAsset({ name: 'HeavyImage', transferSizeKB: 250, cpuTimeMs: 100, layoutShift: 0 })
    expect(tracker.isWithinBudget()).toBe(false)
  })
})
