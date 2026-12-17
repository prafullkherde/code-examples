import { UserCard, UserProps } from '../src/index';

describe('UserCard component contract', () => {
  test('renders with required props only', () => {
    const props: UserProps = { name: 'Alice', age: 30 };
    const card = new UserCard(props);
    const output = card.render();
    expect(output).toEqual({
      type: 'UserCard',
      props: { name: 'Alice', age: 30 },
    });
  });

  test('renders with optional email prop', () => {
    const props: UserProps = { name: 'Bob', age: 25, email: 'bob@example.com' };
    const card = new UserCard(props);
    const output = card.render();
    expect(output).toEqual({
      type: 'UserCard',
      props: { name: 'Bob', age: 25, email: 'bob@example.com' },
    });
  });
});
