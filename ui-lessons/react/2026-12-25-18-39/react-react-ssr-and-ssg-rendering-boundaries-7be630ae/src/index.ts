type Props = { message: string };

// Simple component that returns an HTML fragment as a string.
function MyComponent(props: Props): string {
  return `<p>${props.message}</p>`;
}

// Fetch function can be synchronous (string) or asynchronous (Promise<string>).
type FetchFn = () => string | Promise<string>;

export class Renderer {
  constructor(private strategy: 'ssr' | 'ssg' | 'client', private fetchData: FetchFn) {}

  async render(): Promise<string> {
    let data: string;
    if (this.strategy !== 'client') {
      // SSR/SSG: data must be ready before rendering.
      const result = this.fetchData();
      data = typeof result === 'string' ? result : await result;
    } else {
      // Client‑only: show placeholder first.
      data = 'Loading…';
    }
    const body = MyComponent({ message: data });
    return `<!DOCTYPE html><html><head><title>Demo</title></head><body>${body}</body></html>`;
  }
}

// Manual runner for npm start.
if (require.main === module) {
  const fetch = () => 'Fetched data';
  const strategies: Array<'ssr' | 'ssg' | 'client'> = ['ssr', 'ssg', 'client'];
  (async () => {
    for (const s of strategies) {
      const renderer = new Renderer(s, fetch);
      console.log(`--- ${s.toUpperCase()} ---`);
      console.log(await renderer.render());
    }
  })();
}
