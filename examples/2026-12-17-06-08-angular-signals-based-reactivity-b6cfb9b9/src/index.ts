type Subscriber = () => void;

/** Simple Signal implementation */
class Signal<T> {
  private _value: T;
  private subscribers = new Set<Subscriber>();

  constructor(initial: T) {
    this._value = initial;
  }

  get(): T {
    // Register dependency if we are currently tracking a computed/effect
    if (Signal.currentlyTracking) {
      Signal.currentlyTracking.add(this);
    }
    return this._value;
  }

  set(value: T): void {
    if (Object.is(this._value, value)) return;
    this._value = value;
    // Notify subscribers
    for (const sub of this.subscribers) {
      sub();
    }
  }

  /** Internal: used by computed/effect to subscribe */
  _subscribe(sub: Subscriber) {
    this.subscribers.add(sub);
  }

  /** Internal: used by computed/effect to unsubscribe */
  _unsubscribe(sub: Subscriber) {
    this.subscribers.delete(sub);
  }

  /** Global tracking set used during evaluation */
  static currentlyTracking: Set<Signal<any>> | null = null;
}

/** Computed signal */
function computed<T>(fn: () => T): Signal<T> {
  const result = new Signal<T>(fn() as T);
  // Function to recompute and notify its own subscribers
  const recompute = () => {
    // Unsubscribe from old dependencies
    for (const dep of deps) {
      dep._unsubscribe(recompute);
    }
    // Track new dependencies
    Signal.currentlyTracking = new Set();
    const newValue = fn();
    const newDeps = Signal.currentlyTracking;
    Signal.currentlyTracking = null;
    // Subscribe to new dependencies
    for (const dep of newDeps) {
      dep._subscribe(recompute);
    }
    deps = newDeps;
    result.set(newValue);
  };
  // Initial dependencies subscription
  let deps = new Set<Signal<any>>();
  recompute();
  return result;
}

/** Effect – runs side‑effects when dependencies change */
function effect(fn: () => void): void {
  const runner = () => {
    // Unsubscribe from previous deps
    for (const dep of deps) {
      dep._unsubscribe(runner);
    }
    // Track new deps during execution
    Signal.currentlyTracking = new Set();
    fn();
    const newDeps = Signal.currentlyTracking;
    Signal.currentlyTracking = null;
    // Subscribe again
    for (const dep of newDeps) {
      dep._subscribe(runner);
    }
    deps = newDeps;
  };
  let deps = new Set<Signal<any>>();
  runner();
}

// Demo usage
function main() {
  const count = new Signal<number>(0);
  const doubleCount = computed(() => count.get() * 2);

  console.log('Initial count:', count.get());
  console.log('Double count:', doubleCount.get());

  effect(() => {
    console.log('Effect: count is', count.get(), ', double is', doubleCount.get());
  });

  console.log('--- Updating count to 1 ---');
  count.set(1);

  console.log('--- Updating count to 2 ---');
  count.set(2);
}

if (require.main === module) {
  main();
}

export { Signal, computed, effect };
