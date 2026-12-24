public class Main {
    /**
     * A simple collection that holds an array of ints and provides an iterator.
     */
    public static class CustomIntCollection implements Iterable<Integer> {
        private final int[] data;
        public CustomIntCollection(int[] data) {
            this.data = data.clone(); // protect internal representation
        }
        @Override
        public java.util.Iterator<Integer> iterator() {
            return new IntArrayIterator();
        }
        private class IntArrayIterator implements java.util.Iterator<Integer> {
            private int cursor = 0;
            @Override
            public boolean hasNext() {
                return cursor < data.length;
            }
            @Override
            public Integer next() {
                if (!hasNext()) {
                    throw new java.util.NoSuchElementException();
                }
                return data[cursor++];
            }
            @Override
            public void remove() {
                throw new UnsupportedOperationException("remove not supported");
            }
        }
    }

    /**
     * Demonstrates iterating over the collection and returns the sum of all elements.
     */
    public static int sumAll(Iterable<Integer> iterable) {
        int sum = 0;
        for (int value : iterable) {
            sum += value;
        }
        return sum;
    }

    public static void main(String[] args) {
        int[] numbers = {1, 2, 3, 4, 5};
        CustomIntCollection collection = new CustomIntCollection(numbers);
        System.out.print("Iterating over collection: ");
        for (int n : collection) {
            System.out.print(n + " ");
        }
        System.out.println();
        int total = sumAll(collection);
        System.out.println("Sum computed by iterator: " + total);
    }
}
