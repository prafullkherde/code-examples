public class ExampleTest {
    public static void main(String[] args) {
        // Test that the factory returns the correct class types.
        Main.Logger jul = Main.createLogger("jul");
        assert jul instanceof Main.JULLogger : "Expected JULLogger";
        Main.Logger console = Main.createLogger("console");
        assert console instanceof Main.ConsoleLogger : "Expected ConsoleLogger";

        // Test that calling the methods does not throw and returns void.
        // We cannot capture System.out easily without extra classes, so we just ensure no exception.
        jul.info("test");
        jul.warn("test");
        jul.error("test");
        console.info("test");
        console.warn("test");
        console.error("test");

        System.out.println("All tests passed!");
    }
}
