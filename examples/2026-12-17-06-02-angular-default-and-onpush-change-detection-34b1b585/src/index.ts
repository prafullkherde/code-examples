export interface DemoComponent {
  renderCount: number;
  mutateInput(): void;
  replaceInput(): void;
}

/**
 * Factory that creates a deterministic change‑detection demo.
 * Returns two component‑like objects that obey the contract defined in the repository.
 */
export function createChangeDetectionDemo(): {
  defaultComponent: DemoComponent;
  onPushComponent: DemoComponent;
} {
  // Shared mutable input object
  let input = { value: 0 };

  // Default strategy component – any mutation triggers a render
  const defaultComponent: DemoComponent = {
    renderCount: 1,
    mutateInput() {
      // Mutate the existing input object
      input.value++;
      // Default change detection sees the mutation and re‑renders
      this.renderCount++;
    },
    replaceInput() {
      // Replacing the input also causes a render for completeness
      input = { value: input.value };
      this.renderCount++;
    },
  };

  // OnPush strategy component – only reference changes trigger a render
  const onPushComponent: DemoComponent = {
    renderCount: 1,
    mutateInput() {
      // Mutate without changing the reference – no render
      input.value++;
      // No increment of renderCount
    },
    replaceInput() {
      // Replace the reference – triggers a render
      input = { value: input.value };
      this.renderCount++;
    },
  };

  return { defaultComponent, onPushComponent };
}

// Simple demo when running the file directly
if (require.main === module) {
  const { defaultComponent, onPushComponent } = createChangeDetectionDemo();
  console.log('Initial render counts:', {
    default: defaultComponent.renderCount,
    onPush: onPushComponent.renderCount,
  });

  defaultComponent.mutateInput();
  console.log('After defaultComponent.mutateInput():', {
    default: defaultComponent.renderCount,
    onPush: onPushComponent.renderCount,
  });

  onPushComponent.mutateInput();
  console.log('After onPushComponent.mutateInput():', {
    default: defaultComponent.renderCount,
    onPush: onPushComponent.renderCount,
  });

  onPushComponent.replaceInput();
  console.log('After onPushComponent.replaceInput():', {
    default: defaultComponent.renderCount,
    onPush: onPushComponent.renderCount,
  });
}
