import { InMemoryBrowser, createCounterComponent } from '../src/index';

describe('Counter component with InMemoryBrowser', () => {
  let browser: InMemoryBrowser;
  let component: ReturnType<typeof createCounterComponent>;

  beforeEach(() => {
    browser = new InMemoryBrowser();
    component = createCounterComponent(browser);
  });

  test('initial render shows 0', () => {
    expect(component.render()).toBe('Counter: 0');
  });

  test('emit increment updates storage and render', () => {
    browser.emit('increment');
    expect(browser.getItem('counter')).toBe('1');
    expect(component.render()).toBe('Counter: 1');
  });

  test('multiple increments accumulate correctly', () => {
    browser.emit('increment');
    browser.emit('increment');
    expect(component.render()).toBe('Counter: 2');
  });
});
