import { computeAccessibility, ComponentProps } from '../src/index';

test('disabled button produces ariaDisabled and tabIndex -1', () => {
  const props: ComponentProps = { label: 'Submit', disabled: true };
  const result = computeAccessibility(props);
  expect(result).toEqual({
    role: 'button',
    ariaLabel: 'Submit',
    ariaDisabled: true,
    tabIndex: -1,
  });
});

test('enabled button has no ariaDisabled and tabIndex 0', () => {
  const props: ComponentProps = { label: 'Cancel' };
  const result = computeAccessibility(props);
  expect(result).toEqual({
    role: 'button',
    ariaLabel: 'Cancel',
    tabIndex: 0,
  });
});

test('custom role is respected', () => {
  const props: ComponentProps = { label: 'Toggle', role: 'switch' };
  const result = computeAccessibility(props);
  expect(result.role).toBe('switch');
  expect(result.ariaLabel).toBe('Toggle');
});
