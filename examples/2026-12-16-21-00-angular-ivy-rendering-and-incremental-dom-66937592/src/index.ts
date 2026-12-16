/**
 * Minimal Ivy‑style rendering demo.
 * No external framework imports – pure TypeScript.
 */

// --- Types representing a virtual DOM node ---------------------------------
export type VNode =
  | { type: string; children: VNode[] } // element node
  | { type: '#text'; value: string }; // text node

// --- Renderer interface ------------------------------------------------------
export interface Renderer {
  elementStart(name: string): void;
  elementEnd(): void;
  text(value: string): void;
  getResult(): VNode | null;
}

// --- Simple in‑memory Ivy‑like renderer --------------------------------------
export class IvyRenderer implements Renderer {
  private stack: VNode[] = [];
  private root: VNode | null = null;

  elementStart(name: string): void {
    const node: VNode = { type: name, children: [] };
    if (this.stack.length === 0) {
      this.root = node;
    } else {
      const parent = this.stack[this.stack.length - 1] as any;
      parent.children.push(node);
    }
    this.stack.push(node);
  }

  elementEnd(): void {
    this.stack.pop();
  }

  text(value: string): void {
    const node: VNode = { type: '#text', value };
    if (this.stack.length === 0) {
      // Text at root level – treat as root
      this.root = node;
    } else {
      const parent = this.stack[this.stack.length - 1] as any;
      parent.children.push(node);
    }
  }

  getResult(): VNode | null {
    return this.root;
  }
}

// --- Component contract ------------------------------------------------------
export interface Component {
  render(r: Renderer): void;
}

// --- Example component using the renderer -----------------------------------
export class AppComponent implements Component {
  render(r: Renderer): void {
    r.elementStart('div');
    r.text('Hello');
    r.elementStart('span');
    r.text('World');
    r.elementEnd(); // span
    r.elementEnd(); // div
  }
}

// --- Entry point ------------------------------------------------------------
function main() {
  const renderer = new IvyRenderer();
  const app = new AppComponent();
  app.render(renderer);
  console.log(JSON.stringify(renderer.getResult()));
}

if (require.main === module) {
  main();
}

export { main };
