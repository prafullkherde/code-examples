public class Main {
    /**
     * Checks whether the given string is a palindrome.
     * @param s input string, must not be null
     * @return true if s reads the same forwards and backwards
     */
    public static boolean isPalindrome(String s) {
        int left = 0;
        int right = s.length() - 1;
        while (left < right) {
            if (s.charAt(left) != s.charAt(right)) {
                return false;
            }
            left++;
            right--;
        }
        return true;
    }

    /**
     * Returns the sum of two integers.
     */
    public static int sum(int a, int b) {
        return a + b;
    }

    public static void main(String[] args) {
        System.out.println("Testing utilities:");
        String word1 = "radar";
        String word2 = "hello";
        System.out.println('"' + word1 + '"' + " is a palindrome: " + isPalindrome(word1));
        System.out.println('"' + word2 + '"' + " is a palindrome: " + isPalindrome(word2));
        int a = 3, b = 4;
        System.out.println("Sum of " + a + " and " + b + " is " + sum(a, b));
    }
}
