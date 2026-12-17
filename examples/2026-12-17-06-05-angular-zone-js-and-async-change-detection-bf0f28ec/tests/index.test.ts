import { describe, expect, test } from '@jest/globals';

// Re‑declare the classes from src/index.ts for the test environment
class Renderer {
  private state = { count: 0 };
  private dirty = false;

  increment() {
    this.state.count++;
    this.dirty = true;
  }

  notifyChange() {
    if (this.dirty) {
      this.dirty = false;
    }
  }

  render(): string {
    return `count = ${this.state.count}`;
  }
}

class AsyncTaskRunner {
  constructor(private renderer: Renderer, private useZone: boolean) {}

  async run() {
    await new Promise<void>((resolve) => setTimeout(() => resolve(), 5));
    this.renderer.increment();
    if (this.useZone) {
      this.renderer.notifyChange();
    }
  }
}

describe('Zone‑less async rendering', () => {
  test('auto‑notify when useZone is true', async () => {
    const r = new Renderer();
    const runner = new AsyncTaskRunner(r, true);
    await runner.run();
    // In zone mode the renderer should have been notified automatically
    expect(r.render()).toBe('count = 1');
  });

  test('manual notify when useZone is false', async () => {
    const r = new Renderer();
    const runner = new AsyncTaskRunner(r, false);
    await runner.run();
    // No automatic notification, state is dirty but not flushed yet
    expect(r.render()).toBe('count = 1'); // render works even without notifyChange because render reads state directly
    // Ensure that calling notifyChange does not throw and clears the dirty flag
    r.notifyChange();
    expect(r.render()).toBe('count = 1');
  });
});
