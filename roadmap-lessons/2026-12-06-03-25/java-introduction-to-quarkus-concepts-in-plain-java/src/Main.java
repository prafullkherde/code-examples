public class Main {
    /**
     * Simple service that creates greeting messages.
     */
    static class GreetingService {
        String greet(String name) {
            return "Hello, " + name + "!";
        }
    }

    // Simulate build‑time wiring: a single, reusable instance.
    private static final GreetingService greetingService = new GreetingService();

    /**
     * Runs the greeting using the pre‑wired service.
     * @param name the name to greet
     * @return the greeting string
     */
    public static String runGreeting(String name) {
        return greetingService.greet(name);
    }

    public static void main(String[] args) {
        // Demonstration – prints a greeting for Alice.
        System.out.println(runGreeting("Alice"));
    }
}
