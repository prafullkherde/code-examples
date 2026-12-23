export interface Budget {
  transferSizeKB: number // total network transfer allowed
  cpuTimeMs: number // total main‑thread time allowed
  layoutShift: number // total CLS allowed
}

export interface Asset {
  name: string
  transferSizeKB: number
  cpuTimeMs: number
  layoutShift: number
}

export class BudgetTracker {
  private used: Budget = { transferSizeKB: 0, cpuTimeMs: 0, layoutShift: 0 }
  constructor(private readonly caps: Budget) {}

  addAsset(asset: Asset): void {
    this.used.transferSizeKB += asset.transferSizeKB
    this.used.cpuTimeMs += asset.cpuTimeMs
    this.used.layoutShift += asset.layoutShift
  }

  isWithinBudget(): boolean {
    return (
      this.used.transferSizeKB <= this.caps.transferSizeKB &&
      this.used.cpuTimeMs <= this.caps.cpuTimeMs &&
      this.used.layoutShift <= this.caps.layoutShift
    )
  }

  getUsage(): Budget {
    return { ...this.used }
  }
}

// Deterministic example ----------------------------------------------------
const budget: Budget = { transferSizeKB: 500, cpuTimeMs: 2000, layoutShift: 0.1 }
const tracker = new BudgetTracker(budget)

const html: Asset = { name: 'HTML', transferSizeKB: 50, cpuTimeMs: 100, layoutShift: 0 }
const css: Asset = { name: 'CSS', transferSizeKB: 30, cpuTimeMs: 80, layoutShift: 0 }
const smallImage: Asset = { name: 'SmallImage', transferSizeKB: 20, cpuTimeMs: 30, layoutShift: 0 }
const largeImage: Asset = { name: 'LargeImage', transferSizeKB: 150, cpuTimeMs: 200, layoutShift: 0.02 }
const component: Asset = { name: 'HeroComponent', transferSizeKB: 70, cpuTimeMs: 300, layoutShift: 0.03 }

tracker.addAsset(html)
tracker.addAsset(css)
tracker.addAsset(smallImage)
tracker.addAsset(largeImage)
tracker.addAsset(component)

console.log('Budget passed:', tracker.isWithinBudget())
