export interface VNode {
  type: string;
  props?: Record<string, any>;
  children?: Array<VNode | string>;
}

export function createElement(type: string, props?: Record<string, any>, children?: Array<VNode | string>): VNode {
  return { type, props, children };
}

function render(node: VNode | string): string {
  if (typeof node === 'string') {
    return node;
  }
  const children = (node.children ?? []).map(render).join('');
  return `<${node.type}>${children}</${node.type}>`;
}

export function renderPage(): string {
  const tree = createElement('div', undefined, [
    createElement('h1', undefined, ['Welcome to SSR']),
    createElement('p', undefined, ['This page was rendered on the server.'])
  ]);
  // For the lesson we return only the inner markup of the div for simplicity.
  return (tree.children ?? []).map(render).join('');
}

if (require.main === module) {
  console.log(renderPage());
}
