import { StateStore } from '../src/index';

describe('StateStore reactive state', () => {
  test('initial state is emitted', done => {
    const store = new StateStore({ count: 0, flag: false });
    const values: number[] = [];
    const sub = store.select('count').subscribe(v => values.push(v));
    expect(values).toEqual([0]);
    store.setState({ count: 5 });
    expect(values).toEqual([0, 5]);
    sub.unsubscribe();
    store.destroy();
    done();
  });

  test('distinctUntilChanged prevents duplicate emissions', done => {
    const store = new StateStore({ count: 1 });
    const values: number[] = [];
    const sub = store.select('count').subscribe(v => values.push(v));
    store.setState({ count: 1 }); // same value, should not emit again
    store.setState({ count: 2 });
    expect(values).toEqual([1, 2]);
    sub.unsubscribe();
    store.destroy();
    done();
  });
});
