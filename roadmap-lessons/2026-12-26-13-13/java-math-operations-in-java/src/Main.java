public class Main {
    /** Adds two integers. */
    public static int add(int a, int b) {
        return a + b;
    }

    /** Subtracts second integer from the first. */
    public static int subtract(int a, int b) {
        return a - b;
    }

    /** Multiplies two integers. */
    public static int multiply(int a, int b) {
        return a * b;
    }

    /** Divides first integer by the second, truncating toward zero.
     *  Throws ArithmeticException if divisor is zero.
     */
    public static int divide(int a, int b) {
        return a / b;
    }

    /** Returns the remainder of integer division (a % b).
     *  Throws ArithmeticException if divisor is zero.
     */
    public static int modulus(int a, int b) {
        return a % b;
    }

    public static void main(String[] args) {
        System.out.println("add(5, 3) = " + add(5, 3));
        System.out.println("subtract(5, 8) = " + subtract(5, 8));
        System.out.println("multiply(4, 6) = " + multiply(4, 6));
        System.out.println("divide(7, 3) = " + divide(7, 3));
        System.out.println("modulus(7, 3) = " + modulus(7, 3));
    }
}
