public class Main {
    // A constant field (static final) demonstrating basic syntax
    public static final double PI = 3.141592653589793;

    // Simple method returning the sum of two integers
    public static int sum(int a, int b) {
        return a + b;
    }

    // Simple method returning the product of two integers
    public static int product(int a, int b) {
        return a * b;
    }

    // Method returning a boolean comparison
    public static boolean isGreater(int x, int y) {
        return x > y;
    }

    // Method returning the average of three doubles
    public static double average(double a, double b, double c) {
        return (a + b + c) / 3.0;
    }

    // Method returning the first character of a string
    public static char firstChar(String s) {
        return s.charAt(0);
    }

    public static void main(String[] args) {
        System.out.println("Sum of 3 and 5 = " + sum(3, 5));
        System.out.println("Product of 4 and 6 = " + product(4, 6));
        System.out.println("Is 10 greater than 7? " + isGreater(10, 7));
        System.out.println("Average of 2.0, 4.0, 6.0 = " + average(2.0, 4.0, 6.0));
        System.out.println("First character of \"Java\" = " + firstChar("Java"));
    }
}
