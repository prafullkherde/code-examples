import { IvyRenderer, AppComponent } from '../src/index';

test('IvyRenderer builds correct virtual tree', () => {
  const renderer = new IvyRenderer();
  const app = new AppComponent();
  app.render(renderer);
  const result = renderer.getResult();
  const expected = {
    type: 'div',
    children: [
      { type: '#text', value: 'Hello' },
      {
        type: 'span',
        children: [{ type: '#text', value: 'World' }],
      },
    ],
  };
  expect(result).toEqual(expected);
});
