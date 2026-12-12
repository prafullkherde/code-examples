public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions when running: java -ea -cp build ExampleTest
        int result = Main.add(5, 7);
        // Expected 12
        assert result == 12 : "add(5,7) should be 12, got " + result;

        // Test another case
        result = Main.add(-2, 3);
        assert result == 1 : "add(-2,3) should be 1, got " + result;

        System.out.println("All tests passed!");
    }
}
