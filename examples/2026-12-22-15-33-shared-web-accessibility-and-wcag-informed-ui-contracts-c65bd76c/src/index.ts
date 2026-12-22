export interface ComponentProps {
  /** Visible text for the control */
  label: string;
  /** When true the control is not interactive */
  disabled?: boolean;
  /** Optional explicit ARIA role */
  role?: string;
}

/** Resulting accessible description that a renderer can spread onto a DOM element */
export interface AccessibleDescription {
  role: string;
  ariaLabel: string;
  /** Present only when the element is disabled */
  ariaDisabled?: true;
  /** Tab order – -1 removes from focus, 0 includes it */
  tabIndex: number;
}

/** Pure function that converts component props into an accessibility contract */
export function computeAccessibility(props: ComponentProps): AccessibleDescription {
  const description: AccessibleDescription = {
    role: props.role ?? 'button',
    ariaLabel: props.label,
    tabIndex: 0,
  };

  if (props.disabled) {
    description.ariaDisabled = true;
    description.tabIndex = -1; // remove from keyboard navigation
  }

  return description;
}

// Example usage when the module is executed directly
if (require.main === module) {
  const example: ComponentProps = { label: 'Submit', disabled: true };
  console.log(computeAccessibility(example));
}
