// TypeScript representation of a simple Module Federation scenario

// 1️⃣ Contract shared between host and remote
export interface CounterApi {
  /** current counter value */
  getValue(): number;
  /** increase the counter by one */
  increment(): void;
}

// 2️⃣ In‑memory container that mimics Webpack's federation runtime
type RemoteFactory = () => CounterApi;
const RemoteRegistry = new Map<string, RemoteFactory>();

/** Remote calls this to expose its implementation */
export function registerRemote(name: string, factory: RemoteFactory): void {
  if (RemoteRegistry.has(name)) {
    throw new Error(`Remote '${name}' is already registered`);
  }
  RemoteRegistry.set(name, factory);
}

/** Host uses this to obtain the remote API */
export function loadRemote(name: string): CounterApi {
  const factory = RemoteRegistry.get(name);
  if (!factory) {
    throw new Error(`Remote '${name}' not found`);
  }
  return factory();
}

// 3️⃣ Remote implementation – registers itself when the module is evaluated
const counterRemote = (() => {
  let count = 0;
  const api: CounterApi = {
    getValue: () => count,
    increment: () => {
      count += 1;
    },
  };
  return api;
})();

// Register the remote under a stable name
registerRemote('counter', () => counterRemote);

// 4️⃣ Host code – loads the remote and uses the contract
export function runHost(): number {
  const remote = loadRemote('counter');
  remote.increment(); // count = 1
  remote.increment(); // count = 2
  return remote.getValue();
}

// When executed directly, show the result
if (require.main === module) {
  const final = runHost();
  console.log('Final counter value:', final);
}
