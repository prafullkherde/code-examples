type Constructor<T = {}> = new (...args: any[]) => T;

/**
 * Class decorator that records a logical component name.
 * The name is stored on the constructor under the `componentName` symbol.
 */
function ComponentName(name: string) {
  const key = Symbol.for('componentName');
  return function <T extends Constructor>(ctor: T) {
    Object.defineProperty(ctor, key, { value: name, writable: false });
    return ctor;
  };
}

/** Generic base class for a UI component. */
abstract class Component<Props> {
  /** Props supplied at construction time. */
  protected readonly props: Props;
  constructor(props: Props) {
    this.props = props;
  }

  /** Render returns a plain description of the UI element. */
  abstract render(): Record<string, unknown>;

  /** Retrieve the logical component name set by the decorator. */
  static getComponentName(this: any): string {
    const key = Symbol.for('componentName');
    return this[key] ?? 'UnnamedComponent';
  }
}

/** Utility type to extract the Props type from a Component subclass. */
type ComponentProps<C extends Component<any>> = C extends Component<infer P> ? P : never;

/** Example concrete component using generics and utility types. */
interface UserProps {
  name: string;
  age: number;
  /** Optional email – may be omitted when constructing the component. */
  email?: string;
}

@ComponentName('UserCard')
class UserCard extends Component<UserProps> {
  render() {
    // Use Partial to allow omission of optional fields at runtime.
    const renderedProps: Partial<UserProps> = { ...this.props };
    return {
      type: (this.constructor as any).getComponentName(),
      props: renderedProps,
    };
  }
}

// Demo execution when the file is run directly.
if (require.main === module) {
  const card = new UserCard({ name: 'Alice', age: 30 });
  console.log(JSON.stringify(card.render(), null, 2));
}

export { Component, ComponentName, ComponentProps, UserCard, UserProps };
