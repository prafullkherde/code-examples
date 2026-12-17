import { Signal, computed, effect } from '../src/index';

test('signal basic get/set works', () => {
  const s = new Signal<string>('a');
  expect(s.get()).toBe('a');
  s.set('b');
  expect(s.get()).toBe('b');
});

test('computed updates when dependency changes', () => {
  const base = new Signal<number>(2);
  const double = computed(() => base.get() * 2);
  expect(double.get()).toBe(4);
  base.set(5);
  expect(double.get()).toBe(10);
});

test('effect runs on initial evaluation and on changes', () => {
  const log: string[] = [];
  const a = new Signal<number>(1);
  const b = computed(() => a.get() + 1);

  effect(() => {
    log.push(`a=${a.get()}, b=${b.get()}`);
  });

  expect(log).toEqual(['a=1, b=2']);
  a.set(3);
  expect(log).toEqual(['a=1, b=2', 'a=3, b=4']);
});
