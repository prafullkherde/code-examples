import {Host, Logger, Component, RemoteModule} from '../src/index';

test('host renders remote component and shares logger instance', () => {
  const host = new Host();
  // spy on console.log
  const logs: string[] = [];
  const originalLog = console.log;
  console.log = (msg: string) => logs.push(msg as string);

  // remote that uses logger
  class TestWidget implements Component<{msg: string; logger: Logger}> {
    render({msg, logger}) {
      logger.log(`TestWidget: ${msg}`);
      return 'ok';
    }
  }
  const remote: RemoteModule = {component: new TestWidget()};
  host.register('test', remote);
  host.renderRemote('test', {msg: 'unit'});

  // restore console
  console.log = originalLog;
  expect(logs).toContain('[Host] TestWidget: unit');
});
