/**
 * Simple TypeScript model of a native federation contract.
 */

// Contract that every remote module must satisfy.
export interface RemoteModule {
  /** Human readable name of the remote */
  readonly name: string;
  /** Returns module‑specific data */
  getData(): string;
}

// Concrete remote implementations.
class UserModule implements RemoteModule {
  readonly name = 'user';
  getData(): string {
    return 'Alice';
  }
}

class ProductModule implements RemoteModule {
  readonly name = 'product';
  getData(): string {
    return 'Widget';
  }
}

// Deterministic in‑memory registry.
const registry: Record<string, RemoteModule> = {
  user: new UserModule(),
  product: new ProductModule(),
};

/**
 * Loads a remote module by name.
 * Returns undefined when the name is not registered.
 */
export function loadRemote(name: string): RemoteModule | undefined {
  return registry[name];
}

// Demo when executed directly via `npm start`.
if (require.main === module) {
  const remote = loadRemote('user');
  if (remote) {
    console.log(`User data: ${remote.getData()}`);
  } else {
    console.log('Remote not found');
  }
}
