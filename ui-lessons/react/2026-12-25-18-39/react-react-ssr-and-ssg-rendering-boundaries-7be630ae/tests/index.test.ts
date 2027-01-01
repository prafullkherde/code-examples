import { Renderer } from '../src/index';

test('SSR renders fetched data', async () => {
  const r = new Renderer('ssr', () => 'SSR data');
  const out = await r.render();
  expect(out).toContain('<p>SSR data</p>');
});

test('SSG renders fetched data', async () => {
  const r = new Renderer('ssg', () => Promise.resolve('SSG data'));
  const out = await r.render();
  expect(out).toContain('<p>SSG data</p>');
});

test('Client renders placeholder before data', async () => {
  const r = new Renderer('client', () => 'Client data');
  const out = await r.render();
  expect(out).toContain('<p>Loading…</p>');
});
