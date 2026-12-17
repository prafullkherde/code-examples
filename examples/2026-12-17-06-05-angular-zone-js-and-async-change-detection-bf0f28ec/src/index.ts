// Simple in‑memory renderer model
class Renderer {
  private state = { count: 0 };
  private dirty = false;

  // Called by component logic to change state
  increment() {
    this.state.count++;
    this.dirty = true;
  }

  // In a real framework this would schedule a micro‑task; here we expose it
  notifyChange() {
    if (this.dirty) {
      console.log(this.render());
      this.dirty = false;
    }
  }

  // Returns a string representation – useful for tests
  render(): string {
    return `count = ${this.state.count}`;
  }
}

// Simulates an async operation that may or may not auto‑notify
class AsyncTaskRunner {
  constructor(private renderer: Renderer, private useZone: boolean) {}

  async run() {
    // Simulate async work
    await new Promise<void>((resolve) => setTimeout(() => resolve(), 10));
    this.renderer.increment();
    if (this.useZone) {
      // Zone‑like behaviour: automatically tell the framework to render
      this.renderer.notifyChange();
    }
    // If useZone is false, the caller must call notifyChange()
  }
}

// Demonstration entry point
(async () => {
  const zoneRenderer = new Renderer();
  const zoneRunner = new AsyncTaskRunner(zoneRenderer, true);
  await zoneRunner.run(); // auto‑notify
  console.log('[zone] render:', zoneRenderer.render());

  const noZoneRenderer = new Renderer();
  const noZoneRunner = new AsyncTaskRunner(noZoneRenderer, false);
  await noZoneRunner.run(); // no auto‑notify
  // Manual notification required in zone‑less mode
  noZoneRenderer.notifyChange();
  console.log('[zone-less] render:', noZoneRenderer.render());
})();
