interface Style {
  width?: number; // explicit content width in pixels
  flexGrow?: number; // proportion of remaining space
}

interface Element {
  name: string;
  children?: Element[];
  style?: Style;
}

/** Resolve a style by applying cascade – later definitions win. */
function resolveStyle(style?: Style): Required<Style> {
  return {
    width: style?.width,
    flexGrow: style?.flexGrow ?? 0,
  };
}

/** Compute a flat map of element name → computed width for a simple flex‑row container. */
export function computeFlexRowLayout(root: Element, containerWidth: number): Record<string, number> {
  const result: Record<string, number> = {};

  function walk(node: Element, availableWidth: number) {
    const { width, flexGrow } = resolveStyle(node.style);
    // If width is defined, use it; otherwise compute from flexGrow later.
    const explicitWidth = width ?? 0;
    result[node.name] = explicitWidth; // placeholder, may be updated for flex children
    const children = node.children ?? [];
    if (children.length === 0) {
      // leaf – width already set (explicit or 0)
      return;
    }
    // First pass: sum explicit widths and total flexGrow among children.
    let totalExplicit = 0;
    let totalFlexGrow = 0;
    for (const child of children) {
      const childStyle = resolveStyle(child.style);
      if (childStyle.width !== undefined) {
        totalExplicit += childStyle.width;
      } else {
        totalFlexGrow += childStyle.flexGrow ?? 0;
      }
    }
    const remaining = Math.max(availableWidth - totalExplicit, 0);
    // Second pass: assign widths.
    for (const child of children) {
      const childStyle = resolveStyle(child.style);
      let childWidth: number;
      if (childStyle.width !== undefined) {
        childWidth = childStyle.width;
      } else if (totalFlexGrow > 0) {
        childWidth = (remaining * (childStyle.flexGrow ?? 0)) / totalFlexGrow;
      } else {
        childWidth = 0;
      }
      result[child.name] = childWidth;
      // Recurse with the width allocated to this child as its container width.
      walk(child, childWidth);
    }
  }

  // Root uses the full container width.
  result[root.name] = containerWidth;
  walk(root, containerWidth);
  return result;
}

// Example usage printed when the file is run directly.
if (require.main === module) {
  const tree: Element = {
    name: 'root',
    children: [
      { name: 'header', style: { width: 200 } },
      {
        name: 'content',
        style: { flexGrow: 1 },
        children: [
          { name: 'article', style: { flexGrow: 2 } },
          { name: 'sidebar', style: { width: 100 } },
        ],
      },
    ],
  };
  const layout = computeFlexRowLayout(tree, 800);
  console.log(layout);
}
