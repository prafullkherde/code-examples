import { BehaviorSubject, Observable } from 'rxjs';
import { map, distinctUntilChanged } from 'rxjs/operators';

/**
 * Simple reactive store for demo purposes.
 * State is an object of generic shape T.
 */
export class StateStore<T extends object> {
  private readonly _state$: BehaviorSubject<T>;
  private readonly subscriptions: Set<any> = new Set();

  constructor(initialState: T) {
    this._state$ = new BehaviorSubject<T>(initialState);
  }

  /** Observable of the whole state (read‑only). */
  get state$(): Observable<T> {
    return this._state$.asObservable();
  }

  /** Merge a partial state and emit the new value. */
  setState(partial: Partial<T>): void {
    const current = this._state$.getValue();
    const next = { ...current, ...partial } as T;
    this._state$.next(next);
  }

  /** Create a derived observable for a specific key. */
  select<K extends keyof T>(key: K): Observable<T[K]> {
    const derived = this.state$.pipe(
      map(state => state[key]),
      distinctUntilChanged()
    );
    // Track subscription for later cleanup
    const origSubscribe = derived.subscribe.bind(derived);
    // Wrap subscribe to keep reference for destroy()
    const wrapped = (observer: any) => {
      const sub = origSubscribe(observer);
      this.subscriptions.add(sub);
      return sub;
    };
    // Return an Observable with the wrapped subscribe
    return new Observable<T[K]>(wrapped);
  }

  /** Unsubscribe all tracked subscriptions and complete the store. */
  destroy(): void {
    this.subscriptions.forEach(sub => sub.unsubscribe());
    this.subscriptions.clear();
    this._state$.complete();
  }
}

// Demo execution (runs when file is executed via tsx)
if (require.main === module) {
  const store = new StateStore({ count: 0 });

  const countSub = store.select('count').subscribe(value => {
    console.log('Count is', value);
  });

  store.setState({ count: 1 });
  store.setState({ count: 2 });

  // Cleanup
  store.destroy();
}
