import { Greeter, getMetadata } from '../src/index';

describe('LogCreation decorator', () => {
  let consoleOutput: string[] = [];
  const mockedLog = (msg: string) => consoleOutput.push(msg);

  beforeAll(() => {
    jest.spyOn(console, 'log').mockImplementation(mockedLog);
  });

  afterAll(() => {
    (console.log as jest.Mock).mockRestore();
  });

  test('logs once per instance creation', () => {
    const greeter = new Greeter('Test');
    greeter.greet();
    expect(consoleOutput).toEqual([
      '[LogCreation] Creating instance of Greeter',
      'Test'
    ]);
  });

  test('stores and retrieves metadata', () => {
    const meta = getMetadata(Greeter);
    expect(meta).toHaveProperty('friendlyName', 'Greeter');
  });

  test('instance retains original type', () => {
    const greeter: Greeter = new Greeter('Typed');
    expect(greeter).toBeInstanceOf(Greeter);
    // TypeScript compile‑time check ensures greeter.message exists
    expect(greeter.message).toBe('Typed');
  });
});
