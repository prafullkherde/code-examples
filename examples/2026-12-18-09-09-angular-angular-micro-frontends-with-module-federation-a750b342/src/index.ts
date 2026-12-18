// Simple shared service used by both host and remote
class Logger {
  private prefix = '[Host]';
  log(message: string) {
    console.log(`${this.prefix} ${message}`);
  }
}

// Generic component interface
interface Component<P> {
  render(props: P): string;
}

// Remote module contract
interface RemoteModule {
  component: Component<any>;
  providers?: any[]; // optional extra providers
}

// Host that can register and use remotes
class Host {
  private logger = new Logger();
  private remotes = new Map<string, RemoteModule>();

  register(name: string, remote: RemoteModule) {
    this.remotes.set(name, remote);
  }

  // Resolve a remote component and render it with given props
  renderRemote<T>(name: string, props: T): string {
    const remote = this.remotes.get(name);
    if (!remote) throw new Error(`Remote ${name} not found`);
    // Inject shared logger if the component expects it via props
    const enrichedProps = { ...(props as any), logger: this.logger } as T;
    return remote.component.render(enrichedProps);
  }
}

// Example remote implementation
class RemoteWidget implements Component<{message: string; logger: Logger}> {
  render({message, logger}) {
    logger.log(`Rendering RemoteWidget with message: ${message}`);
    return `RemoteWidget rendered`;
  }
}

// Exported remote module definition
export const remoteModule: RemoteModule = {
  component: new RemoteWidget()
};

// Demo entry point
function main() {
  const host = new Host();
  host.register('widget', remoteModule);
  // Host renders the remote, passing only its own data; logger is injected automatically
  host.renderRemote('widget', {message: 'Hello from Remote!'});
}

if (require.main === module) {
  main();
}

export {Host, Logger, Component, RemoteModule};
