public class ExampleTest {
    public static void main(String[] args) {
        // Test sumArray
        int[] arr = {4, 5, 6};
        int expectedArraySum = 15;
        int actualArraySum = Main.sumArray(arr);
        if (actualArraySum != expectedArraySum) {
            throw new AssertionError("sumArray failed: expected " + expectedArraySum + " but got " + actualArraySum);
        }

        // Test sumList
        java.util.List<Integer> list = java.util.Arrays.asList(4, 5, 6);
        int expectedListSum = 15;
        int actualListSum = Main.sumList(list);
        if (actualListSum != expectedListSum) {
            throw new AssertionError("sumList failed: expected " + expectedListSum + " but got " + actualListSum);
        }

        System.out.println("All tests passed!");
    }
}
