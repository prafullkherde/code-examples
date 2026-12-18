import { demo } from '../src/index';

test('demo returns execution order sync → micro → macro', () => {
  const result = demo();
  expect(result).toEqual(['sync', 'micro', 'macro']);
});
