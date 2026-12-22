import java.util.List;

public class Main {
    // Sum values in a fixed-size int array
    public static int sumArray(int[] arr) {
        int total = 0;
        for (int v : arr) {
            total += v;
        }
        return total;
    }

    // Sum values in a List<Integer> (ArrayList or any List)
    public static int sumList(List<Integer> list) {
        int total = 0;
        for (int v : list) {
            total += v;
        }
        return total;
    }

    // Demo main method
    public static void main(String[] args) {
        int[] array = {1, 2, 3};
        int arraySum = sumArray(array);
        System.out.println("Sum using array: " + arraySum);

        List<Integer> list = java.util.Arrays.asList(1, 2, 3);
        int listSum = sumList(list);
        System.out.println("Sum using ArrayList: " + listSum);
    }
}
