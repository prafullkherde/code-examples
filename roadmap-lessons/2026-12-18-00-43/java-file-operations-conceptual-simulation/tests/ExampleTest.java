public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions when run with -ea.
        testWriteAndRead();
        testFileExists();
        System.out.println("All tests passed!");
    }

    private static void testWriteAndRead() {
        String path = "/test/file.txt";
        String content = "sample";
        Main.writeFile(path, content);
        String result = Main.readFile(path);
        // Primitive comparison not needed – result is a reference.
        assert java.util.Objects.equals(result, content) : "read content mismatch";
    }

    private static void testFileExists() {
        String existing = "/exists.txt";
        String missing = "/missing.txt";
        Main.writeFile(existing, "data");
        assert Main.fileExists(existing) : "existing file not reported";
        assert !Main.fileExists(missing) : "non‑existent file reported as existing";
    }
}
