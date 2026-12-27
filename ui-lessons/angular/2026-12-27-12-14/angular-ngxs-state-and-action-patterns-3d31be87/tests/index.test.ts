import { SimpleStore, Increment, Reset, counterReducer, CounterState } from '../src/index';

describe('SimpleStore NGXS‑style demo', () => {
  let store: SimpleStore<CounterState>;

  beforeEach(() => {
    store = new SimpleStore<CounterState>({ count: 0 });
  });

  test('initial state is zero', () => {
    expect(store.select.count).toBe(0);
  });

  test('increment action updates count', () => {
    store.dispatch(new Increment(), counterReducer);
    expect(store.select.count).toBe(1);
    store.dispatch(new Increment(3), counterReducer);
    expect(store.select.count).toBe(4);
  });

  test('reset action returns to zero', () => {
    store.dispatch(new Increment(5), counterReducer);
    expect(store.select.count).toBe(5);
    store.dispatch(new Reset(), counterReducer);
    expect(store.select.count).toBe(0);
  });
});
