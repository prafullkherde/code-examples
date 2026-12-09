public class ExampleTest {
    public static void main(String[] args) {
        // Test that the help string matches exactly what we expect.
        String expected = "Usage: java Main [message]\nIf a message is provided, it will be printed back.";
        String actual = Main.getHelp();
        if (!java.util.Objects.equals(expected, actual)) {
            throw new AssertionError("Help text does not match expected.\nExpected: " + expected + "\nActual:   " + actual);
        }
        // Simple primitive check – the length of the help string should be > 0.
        int len = actual.length();
        if (len <= 0) {
            throw new AssertionError("Help text should not be empty.");
        }
        System.out.println("All tests passed!");
    }
}
