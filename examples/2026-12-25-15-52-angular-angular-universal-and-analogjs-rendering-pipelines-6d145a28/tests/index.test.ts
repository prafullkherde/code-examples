import {
  Component,
  renderOnServer,
  renderOnClient,
  simulateBuild,
  staticFiles,
  MockServer
} from "../src/index";

describe("Angular‑Universal‑Analog rendering pipeline", () => {
  test("SSR produces deterministic markup", () => {
    const comp = new Component({ title: MockServer.title });
    const markup = renderOnServer(comp);
    expect(markup).toBe("<h1>Hello, Angular-Universal-Analog!</h1>");
  });

  test("Client hydration matches server markup", () => {
    const comp = new Component({ title: MockServer.title });
    const serverMarkup = renderOnServer(comp);
    // capture console output
    const logSpy = jest.spyOn(console, "log").mockImplementation(() => {});
    renderOnClient(comp, serverMarkup);
    expect(logSpy).toHaveBeenCalledWith(
      expect.stringContaining("hydration successful")
    );
    logSpy.mockRestore();
  });

  test("SSG stores the same markup as SSR", () => {
    simulateBuild();
    const stored = staticFiles["/index.html"];
    expect(stored).toBe("<h1>Hello, Angular-Universal-Analog!</h1>");
  });
});
