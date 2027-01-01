interface Action {
  type: string;
}

// Actions
class Increment implements Action {
  readonly type = 'Increment';
  constructor(public payload: number = 1) {}
}

class Reset implements Action {
  readonly type = 'Reset';
}

// State shape
interface CounterState {
  count: number;
}

// Simple immutable store
class SimpleStore<T> {
  private _state: T;
  constructor(initialState: T) {
    this._state = Object.freeze({ ...initialState });
  }
  // read‑only snapshot
  get select(): T {
    return this._state;
  }
  // dispatch an action and produce next state
  dispatch(action: Action, reducer: (state: T, action: Action) => T): void {
    const next = reducer(this._state, action);
    this._state = Object.freeze({ ...next });
  }
}

// Reducer for CounterState
function counterReducer(state: CounterState, action: Action): CounterState {
  switch (action.type) {
    case 'Increment':
      const inc = action as Increment;
      return { count: state.count + inc.payload };
    case 'Reset':
      return { count: 0 };
    default:
      return state;
  }
}

// Demo execution (run with "npm run start")
const store = new SimpleStore<CounterState>({ count: 0 });
console.log('Initial:', store.select.count);
store.dispatch(new Increment(), counterReducer);
console.log('After increment:', store.select.count);
store.dispatch(new Increment(2), counterReducer);
console.log('After increment:', store.select.count);
store.dispatch(new Reset(), counterReducer);
console.log('After reset:', store.select.count);

export { SimpleStore, Increment, Reset, counterReducer, CounterState };
