public class Main {
    /**
     * Public API of the "calc" module: adds two integers.
     */
    public static int add(int a, int b) {
        // Simple public operation that internally may use hidden helpers.
        return a + b;
    }

    /**
     * Private helper that is not part of the module's API.
     * Demonstrates encapsulation: callers cannot see or call this method.
     */
    private static int multiply(int a, int b) {
        return a * b;
    }

    /**
     * Demo entry point showing the public method in action.
     */
    public static void main(String[] args) {
        int a = 3;
        int b = 4;
        int sum = add(a, b);
        System.out.println(a + " + " + b + " = " + sum);
    }
}
