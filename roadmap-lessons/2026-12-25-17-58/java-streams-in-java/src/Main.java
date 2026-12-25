import java.util.List;
import java.util.stream.Collectors;

public class Main {
    /**
     * Returns a new list containing only the even numbers from the input list.
     */
    public static List<Integer> getEvenNumbers(List<Integer> numbers) {
        // Create a stream, filter even values, collect back to a list
        return numbers.stream()
                      .filter(i -> i % 2 == 0)
                      .toList(); // Java 16+ collector
    }

    /**
     * Returns the sum of all integers in the given list.
     */
    public static int sum(List<Integer> numbers) {
        // IntStream makes summing primitive ints efficient
        return numbers.stream()
                      .mapToInt(Integer::intValue)
                      .sum();
    }

    public static void main(String[] args) {
        List<Integer> list = List.of(1, 2, 3, 4, 5, 6);
        System.out.println("Original list: " + list);
        List<Integer> evens = getEvenNumbers(list);
        System.out.println("Even numbers: " + evens);
        int total = sum(evens);
        System.out.println("Sum of evens: " + total);
    }
}
