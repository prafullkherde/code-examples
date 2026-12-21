// Minimal browser abstraction
export interface IBrowser {
  // Event handling
  on(event: string, listener: () => void): void;
  off(event: string, listener: () => void): void;
  emit(event: string): void;
  // Simple string storage
  getItem(key: string): string | null;
  setItem(key: string, value: string): void;
}

// In‑memory implementation used for tests and Node execution
export class InMemoryBrowser implements IBrowser {
  private listeners: Record<string, Set<() => void>> = {};
  private storage: Record<string, string> = {};

  on(event: string, listener: () => void): void {
    if (!this.listeners[event]) this.listeners[event] = new Set();
    this.listeners[event].add(listener);
  }

  off(event: string, listener: () => void): void {
    this.listeners[event]?.delete(listener);
  }

  emit(event: string): void {
    this.listeners[event]?.forEach((fn) => fn());
  }

  getItem(key: string): string | null {
    return Object.prototype.hasOwnProperty.call(this.storage, key)
      ? this.storage[key]
      : null;
  }

  setItem(key: string, value: string): void {
    this.storage[key] = value;
  }
}

// Simple counter component using the abstraction
export function createCounterComponent(browser: IBrowser) {
  const COUNTER_KEY = 'counter';

  // Initialise storage if missing
  if (browser.getItem(COUNTER_KEY) === null) {
    browser.setItem(COUNTER_KEY, '0');
  }

  // React to "increment" events
  browser.on('increment', () => {
    const current = Number(browser.getItem(COUNTER_KEY) ?? '0');
    browser.setItem(COUNTER_KEY, String(current + 1));
  });

  // Pure render function – could be SSR‑friendly
  function render(): string {
    const value = browser.getItem(COUNTER_KEY) ?? '0';
    return `Counter: ${value}`;
  }

  return { render };
}

// Demo when run directly
if (require.main === module) {
  const browser = new InMemoryBrowser();
  const component = createCounterComponent(browser);
  console.log(component.render()); // Counter: 0
  browser.emit('increment');
  console.log(component.render()); // Counter: 1
}
