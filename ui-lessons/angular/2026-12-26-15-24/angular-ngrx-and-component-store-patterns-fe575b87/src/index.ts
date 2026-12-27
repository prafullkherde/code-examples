// Simple in‑memory model of a global NgRx Store and a Component Store

// ----- Global Store -------------------------------------------------------
interface AppState {
  counter: number
}

type Action = { type: 'INC' } | { type: 'DEC' }

class GlobalStore {
  private state: AppState = { counter: 0 }
  getState(): AppState {
    return this.state
  }
  dispatch(action: Action) {
    // pure reducer logic
    switch (action.type) {
      case 'INC':
        this.state = { counter: this.state.counter + 1 }
        break
      case 'DEC':
        this.state = { counter: this.state.counter - 1 }
        break
    }
  }
}

// ----- Component Store -----------------------------------------------------
class ComponentStore {
  private counter = 0
  get selectCounter(): number {
    return this.counter
  }
  increment() {
    this.counter++
  }
  decrement() {
    this.counter--
  }
}

// ----- Demo ---------------------------------------------------------------
export function demo(): { global: number; component: number } {
  const global = new GlobalStore()
  const component = new ComponentStore()

  // Simulate a UI click that both stores respond to
  global.dispatch({ type: 'INC' })
  component.increment()

  console.log('Global counter:', global.getState().counter)
  console.log('Component counter:', component.selectCounter)

  return {
    global: global.getState().counter,
    component: component.selectCounter,
  }
}

// Run when executed directly
if (require.main === module) {
  demo()
}
