# Angular SSR capstone: server rendering and browser boundaries

This is a real Angular SSR application, not a framework-free simulation. The
same standalone component is rendered by Angular on the server and then
hydrated in the browser.

## Problem to solve

Render useful HTML before the browser JavaScript loads, while keeping
browser-only behavior out of the server execution path.

## Run it

Requirements: Node.js 22+ and npm.

```bash
npm ci
npm run build
npm run serve:ssr:angular-ssr-capstone
```

Open `http://localhost:4000/`. The server response contains the page heading
before hydration. The component uses `isPlatformBrowser` to mark the browser
enhancement without accessing browser globals during SSR.

Run the unit tests with:

```bash
npm test -- --watch=false
```

## Code map

- `src/app/app.ts` - standalone component and server/browser boundary.
- `src/main.server.ts` - Angular server bootstrap.
- `src/server.ts` - Node request handler backed by `AngularNodeAppEngine`.
- `src/app/app.spec.ts` - component rendering contract.

## Limitations

This is intentionally a small capstone. It demonstrates real Angular SSR
bootstrapping and hydration boundaries, but it does not represent a complete
production deployment, caching strategy, authentication setup, or observability
stack.
