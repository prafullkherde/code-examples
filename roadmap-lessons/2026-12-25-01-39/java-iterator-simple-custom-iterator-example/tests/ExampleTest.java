public class ExampleTest {
    public static void main(String[] args) {
        // Prepare test data
        int[] data = {1, 2, 3, 4, 5};
        Main.CustomIntCollection col = new Main.CustomIntCollection(data);

        // Test sumAll returns expected total
        int expectedSum = 15;
        int actualSum = Main.sumAll(col);
        if (actualSum != expectedSum) {
            throw new AssertionError("sumAll returned " + actualSum + ", expected " + expectedSum);
        }

        // Test iterator contract: hasNext/next sequence
        java.util.Iterator<Integer> it = col.iterator();
        int index = 0;
        while (it.hasNext()) {
            int value = it.next();
            if (value != data[index]) {
                throw new AssertionError("Iterator returned " + value + " at index " + index + ", expected " + data[index]);
            }
            index++;
        }
        if (index != data.length) {
            throw new AssertionError("Iterator did not iterate over all elements");
        }
        // Ensure NoSuchElementException is thrown after end
        boolean threw = false;
        try {
            it.next();
        } catch (java.util.NoSuchElementException e) {
            threw = true;
        }
        if (!threw) {
            throw new AssertionError("Iterator.next() should throw after exhaustion");
        }

        System.out.println("All tests passed!");
    }
}
