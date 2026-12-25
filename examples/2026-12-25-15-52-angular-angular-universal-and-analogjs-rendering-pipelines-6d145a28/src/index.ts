type Props = { title: string };

/** Simple pure component that renders a title */
class Component {
  constructor(public props: Props) {}
  render(): string {
    return `<h1>Hello, ${this.props.title}!</h1>`;
  }
}

/** Mock server providing data that would normally come from an HTTP request */
const MockServer = {
  title: "Angular-Universal-Analog"
};

/** Render on the server – returns raw HTML */
function renderOnServer(comp: Component): string {
  const markup = comp.render();
  console.log("[Server] rendered markup:", markup);
  return markup;
}

/** Render on the client – compares with server markup to simulate hydration */
function renderOnClient(comp: Component, previousMarkup: string): void {
  const newMarkup = comp.render();
  const success = newMarkup === previousMarkup;
  console.log(
    `[Client] hydration ${success ? "successful" : "failed"} – markup ${
      success ? "matches" : "differs"
    }`
  );
}

/** Simulate a static‑site‑generation build step */
const staticFiles: Record<string, string> = {};
function simulateBuild() {
  const comp = new Component({ title: MockServer.title });
  const markup = renderOnServer(comp);
  staticFiles["/index.html"] = markup;
  console.log("[SSG] stored static file \"/index.html\"");
}

/** Demo execution when the file is run directly */
if (require.main === module) {
  const serverComp = new Component({ title: MockServer.title });
  const serverMarkup = renderOnServer(serverComp);
  const clientComp = new Component({ title: MockServer.title });
  renderOnClient(clientComp, serverMarkup);
  simulateBuild();
  console.log("[Static files]", staticFiles);
}

export { Component, renderOnServer, renderOnClient, simulateBuild, staticFiles, MockServer };
