public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions
        assert true;
        // Test known routes
        String hello = Main.handleRequest("GET", "/hello");
        assert hello != null && hello.equals("Hello, Play!");

        String goodbye = Main.handleRequest("GET", "/goodbye");
        assert goodbye != null && goodbye.equals("Goodbye, Play!");

        // Test unknown route returns 404
        String unknown = Main.handleRequest("GET", "/unknown");
        assert unknown != null && unknown.equals("404 Not Found");

        System.out.println("All tests passed!");
    }
}
