// Simple in‑memory model of JavaScript primitives and the event loop

export class Value<T> {
  constructor(public readonly data: T) {}
}

export class Fn<T extends (...args: any[]) => any> {
  constructor(public readonly impl: T) {}
  call(...args: Parameters<T>): ReturnType<T> {
    return this.impl(...args);
  }
}

export class Module {
  private exports: Record<string, Value<any> | Fn<any>> = {};
  constructor(public readonly map: Record<string, any>) {
    for (const k of Object.keys(map)) {
      const v = map[k];
      this.exports[k] = v instanceof Value || v instanceof Fn ? v : new Value(v);
    }
  }
  get(name: string) {
    return this.exports[name];
  }
}

export class Scheduler {
  private micro: (() => void)[] = [];
  private macro: (() => void)[] = [];
  queueMicrotask(fn: () => void) {
    this.micro.push(fn);
  }
  setTimeout(fn: () => void) {
    this.macro.push(fn);
  }
  runAll() {
    // run microtasks first
    while (this.micro.length) this.micro.shift()!();
    // then macro tasks
    while (this.macro.length) this.macro.shift()!();
  }
}

// Demo that uses the model
export function demo(): string[] {
  const log: string[] = [];
  const scheduler = new Scheduler();

  const modA = new Module({
    greet: new Fn(() => log.push('sync')),
  });

  // synchronous call
  (modA.get('greet') as Fn<() => void>).call();

  // schedule async work
  scheduler.queueMicrotask(() => log.push('micro'));
  scheduler.setTimeout(() => log.push('macro'));

  // run the queued tasks
  scheduler.runAll();
  return log;
}

// When executed directly, show the result
if (require.main === module) {
  console.log(demo());
}
