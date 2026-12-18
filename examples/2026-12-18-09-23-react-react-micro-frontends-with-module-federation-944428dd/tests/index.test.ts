import { runHost, CounterApi, registerRemote, loadRemote } from '../src/index';

describe('Module Federation in‑memory demo', () => {
  test('host can load remote and use its API', () => {
    const result = runHost();
    expect(result).toBe(2);
  });

  test('remote contract enforces correct types', () => {
    const remote: CounterApi = loadRemote('counter');
    remote.increment();
    expect(remote.getValue()).toBe(3); // previous runs left count at 2
  });

  test('registering a duplicate remote throws', () => {
    const factory = () => ({
      getValue: () => 0,
      increment: () => {},
    });
    expect(() => registerRemote('counter', factory)).toThrowError(/already registered/);
  });
});
