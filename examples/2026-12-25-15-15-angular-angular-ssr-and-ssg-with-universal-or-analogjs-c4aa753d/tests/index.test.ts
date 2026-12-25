import { renderPage } from '../src/index';

test('renderPage returns expected HTML string', () => {
  const html = renderPage();
  expect(html).toBe('<h1>Welcome to SSR</h1><p>This page was rendered on the server.</p>');
});
