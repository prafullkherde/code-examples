public class Main {
    // Interface representing a generic message service
    public interface MessageService {
        void sendMessage(String message);
    }

    // A concrete implementation that writes to the console
    public static class ConsoleMessageService implements MessageService {
        @Override
        public void sendMessage(String message) {
            System.out.println(message);
        }
    }

    // Greeter depends on MessageService; dependency is injected via constructor
    public static class Greeter {
        private final MessageService service;

        public Greeter(MessageService service) {
            this.service = service;
        }

        public void greet(String name) {
            service.sendMessage("Hello, " + name + "!");
        }
    }

    // Demonstration entry point
    public static void main(String[] args) {
        MessageService consoleService = new ConsoleMessageService();
        Greeter greeter = new Greeter(consoleService);
        greeter.greet("Dependency Injection");
    }
}
