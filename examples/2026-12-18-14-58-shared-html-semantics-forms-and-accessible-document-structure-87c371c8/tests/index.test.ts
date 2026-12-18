import {buildLoginForm} from '../src/index';

describe('Semantic Form Builder',()=>{
  test('renders a form with linked label and input ids',()=>{
    const formNode = buildLoginForm();
    const html = formNode.render();
    // Expect label for="username" and input id="username"
    expect(html).toMatch(/<label for="username">\s*Username\s*<\/label>/);
    expect(html).toMatch(/<input id="username" type="text" \/>/);
    // Expect label for="password" and input id="password"
    expect(html).toMatch(/<label for="password">\s*Password\s*<\/label>/);
    expect(html).toMatch(/<input id="password" type="password" \/>/);
    // Button
    expect(html).toMatch(/<button type="submit">\s*Login\s*<\/button>/);
  });
});
