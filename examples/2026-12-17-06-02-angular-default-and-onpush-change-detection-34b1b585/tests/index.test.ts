import { createChangeDetectionDemo } from '../src/index';

describe('Change Detection Demo', () => {
  test('invariants are respected', () => {
    const { defaultComponent, onPushComponent } = createChangeDetectionDemo();

    // Initial render counts
    expect(defaultComponent.renderCount).toBe(1);
    expect(onPushComponent.renderCount).toBe(1);

    // mutateInput on default increments its renderCount
    defaultComponent.mutateInput();
    expect(defaultComponent.renderCount).toBe(2);
    // onPush unchanged
    expect(onPushComponent.renderCount).toBe(1);

    // mutateInput on onPush does NOT increment renderCount
    onPushComponent.mutateInput();
    expect(onPushComponent.renderCount).toBe(1);
    // default remains unchanged from previous step
    expect(defaultComponent.renderCount).toBe(2);

    // replaceInput on onPush increments its renderCount
    onPushComponent.replaceInput();
    expect(onPushComponent.renderCount).toBe(2);
    // default stays the same
    expect(defaultComponent.renderCount).toBe(2);
  });
});
