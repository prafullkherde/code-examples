public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions with -ea when running.
        assert Main.add(5, 3) == 8 : "add failed";
        assert Main.subtract(5, 8) == -3 : "subtract failed";
        assert Main.multiply(4, 6) == 24 : "multiply failed";
        assert Main.divide(7, 3) == 2 : "divide failed";
        assert Main.modulus(7, 3) == 1 : "modulus failed";

        System.out.println("All tests passed!");
    }
}
