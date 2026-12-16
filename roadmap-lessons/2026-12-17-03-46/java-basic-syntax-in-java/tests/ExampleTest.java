public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions; the test runner should use -ea
        testSum();
        testProduct();
        testIsGreater();
        testAverage();
        testFirstChar();
        System.out.println("All tests passed!");
    }

    static void testSum() {
        int result = Main.sum(3, 5);
        assert result == 8 : "sum(3,5) should be 8, got " + result;
    }

    static void testProduct() {
        int result = Main.product(4, 6);
        assert result == 24 : "product(4,6) should be 24, got " + result;
    }

    static void testIsGreater() {
        boolean result = Main.isGreater(10, 7);
        assert result == true : "isGreater(10,7) should be true";
    }

    static void testAverage() {
        double result = Main.average(2.0, 4.0, 6.0);
        assert result == 4.0 : "average should be 4.0, got " + result;
    }

    static void testFirstChar() {
        char result = Main.firstChar("Java");
        assert result == 'J' : "firstChar should be 'J', got " + result;
    }
}
