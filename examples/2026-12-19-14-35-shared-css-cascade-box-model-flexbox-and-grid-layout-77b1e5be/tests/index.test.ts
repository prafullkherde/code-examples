import { computeFlexRowLayout } from '../src/index';

describe('computeFlexRowLayout', () => {
  test('calculates widths for a simple flex row hierarchy', () => {
    const tree = {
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
    // Expected calculation:
    // root = 800 (container)
    // header = 200 (explicit)
    // remaining = 600 -> content gets all 600 (flexGrow 1)
    // inside content (container 600):
    //   article flexGrow 2, sidebar explicit 100
    //   explicit total = 100, remaining = 500
    //   totalFlexGrow = 2 -> article gets 500
    expect(layout).toEqual({
      root: 800,
      header: 200,
      content: 600,
      article: 500,
      sidebar: 100,
    });
  });
});
