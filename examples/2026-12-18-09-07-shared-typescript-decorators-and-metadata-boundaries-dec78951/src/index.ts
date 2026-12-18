type Constructor<T = any> = new (...args: any[]) => T;

// Simple in‑memory metadata store
const metadataStore = new Map<Function, Record<string, unknown>>();

export const LogCreation = (name: string) => <T extends Constructor>(Base: T) => {
  // store metadata before we wrap the class
  metadataStore.set(Base, { friendlyName: name });

  // create a subclass that logs on construction
  return class extends Base {
    constructor(...args: any[]) {
      console.log(`[LogCreation] Creating instance of ${name}`);
      super(...args);
    }
  } as T;
};

export const getMetadata = (target: Function) => metadataStore.get(target) ?? {};

@LogCreation('Greeter')
export class Greeter {
  constructor(public message: string) {}
  greet() {
    console.log(this.message);
  }
}

// Example run when executed directly
if (require.main === module) {
  const greeter = new Greeter('Hello, World!');
  greeter.greet();
}
