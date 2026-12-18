export type Attributes = {[key:string]:string};

export class ElementNode {
  constructor(public tag:string, public attrs:Attributes = {}, public children:ElementNode[] = []) {}
  render(indent = 0):string {
    const pad = '  '.repeat(indent);
    const attrs = Object.entries(this.attrs).map(([k,v])=>` ${k}="${v}"`).join('');
    if (this.children.length===0) {
      return `${pad}<${this.tag}${attrs} />`;
    }
    const inner = this.children.map(c=>c.render(indent+1)).join('\n');
    return `${pad}<${this.tag}${attrs}>\n${inner}\n${pad}</${this.tag}>`;
  }
}

// Helper factories
export const form = (...children:ElementNode[])=>new ElementNode('form',{},children);
export const label = (forId:string, text:string)=>new ElementNode('label',{for:forId},[new ElementNode('#text',{},[],text)]);
export const input = (id:string, type:string='text')=>new ElementNode('input',{id,type},[]);
export const button = (type:string='submit', text:string='Submit')=>new ElementNode('button',{type},[new ElementNode('#text',{},[],text)]);

// Text node handling (simplified)
ElementNode.prototype['renderText'] = function(text:string, indent:number){
  const pad = '  '.repeat(indent);
  return `${pad}${text}`;
};
ElementNode.prototype.render = function(indent=0){
  if (this.tag==='#text') return this.renderText((this as any).children[0]||'', indent);
  const pad = '  '.repeat(indent);
  const attrs = Object.entries(this.attrs).map(([k,v])=>` ${k}="${v}"`).join('');
  if (this.children.length===0) {
    return `${pad}<${this.tag}${attrs} />`;
  }
  const inner = this.children.map(c=>c.render(indent+1)).join('\n');
  return `${pad}<${this.tag}${attrs}>\n${inner}\n${pad}</${this.tag}>`;
};

// Build a login form
export const buildLoginForm = () => {
  const usernameId = 'username';
  const passwordId = 'password';
  return form(
    label(usernameId,'Username'),
    input(usernameId,'text'),
    label(passwordId,'Password'),
    input(passwordId,'password'),
    button('submit','Login')
  );
};

// Run example if executed directly
if (require.main===module) {
  console.log(buildLoginForm().render());
}
