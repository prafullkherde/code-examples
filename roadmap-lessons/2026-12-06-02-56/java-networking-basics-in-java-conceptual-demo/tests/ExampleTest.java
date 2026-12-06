public class ExampleTest {
    public static void main(String[] args) {
        testParseUrlWithPort();
        testParseUrlWithoutPort();
        testParseUrlNoPath();
        System.out.println("All tests passed!");
    }

    private static void assertEquals(Object expected, Object actual) {
        if (expected == null ? actual != null : !expected.equals(actual)) {
            throw new AssertionError("Expected: " + expected + ", but got: " + actual);
        }
    }

    private static void testParseUrlWithPort() {
        var info = Main.parseUrl("http://example.com:8080/api");
        assertEquals("http", info.protocol());
        assertEquals("example.com", info.host());
        assertEquals(8080, info.port());
        assertEquals("/api", info.path());
    }

    private static void testParseUrlWithoutPort() {
        var info = Main.parseUrl("https://openai.com/docs");
        assertEquals("https", info.protocol());
        assertEquals("openai.com", info.host());
        assertEquals(-1, info.port());
        assertEquals("/docs", info.path());
    }

    private static void testParseUrlNoPath() {
        var info = Main.parseUrl("ftp://ftp.example.org");
        assertEquals("ftp", info.protocol());
        assertEquals("ftp.example.org", info.host());
        assertEquals(-1, info.port());
        assertEquals("", info.path());
    }
}
