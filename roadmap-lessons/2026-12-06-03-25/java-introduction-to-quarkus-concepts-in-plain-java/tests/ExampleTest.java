public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions when running: java -ea -cp build ExampleTest
        assert testGreeting() : "Greeting test failed";
        System.out.println("All tests passed!");
    }

    private static boolean testGreeting() {
        String expected = "Hello, Bob!";
        String actual = Main.runGreeting("Bob");
        return expected.equals(actual);
    }
}
