import { loadRemote, RemoteModule } from '../src/index';

describe('Native federation contract', () => {
  test('loads user remote and returns correct data', () => {
    const remote = loadRemote('user');
    expect(remote).toBeDefined();
    expect((remote as RemoteModule).name).toBe('user');
    expect(remote?.getData()).toBe('Alice');
  });

  test('loads product remote and returns correct data', () => {
    const remote = loadRemote('product');
    expect(remote).toBeDefined();
    expect((remote as RemoteModule).name).toBe('product');
    expect(remote?.getData()).toBe('Widget');
  });

  test('returns undefined for unknown remote', () => {
    const remote = loadRemote('unknown');
    expect(remote).toBeUndefined();
  });
});
