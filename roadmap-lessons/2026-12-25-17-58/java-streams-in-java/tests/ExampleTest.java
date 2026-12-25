import java.util.List;
import java.util.Objects;

public class ExampleTest {
    public static void main(String[] args) {
        testGetEvenNumbers();
        testSum();
        System.out.println("All tests passed!");
    }

    private static void testGetEvenNumbers() {
        List<Integer> input = List.of(1, 2, 3, 4, 5, 6);
        List<Integer> expected = List.of(2, 4, 6);
        List<Integer> result = Main.getEvenNumbers(input);
        if (!Objects.equals(expected, result)) {
            throw new AssertionError("getEvenNumbers failed: expected " + expected + " but got " + result);
        }
    }

    private static void testSum() {
        List<Integer> evens = List.of(2, 4, 6);
        int expected = 12;
        int result = Main.sum(evens);
        if (expected != result) {
            throw new AssertionError("sum failed: expected " + expected + " but got " + result);
        }
    }
}
