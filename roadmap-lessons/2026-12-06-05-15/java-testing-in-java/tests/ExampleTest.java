public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions when running: java -ea -cp build ExampleTest
        // Test isPalindrome
        assert Main.isPalindrome("level") : "'level' should be a palindrome";
        assert !Main.isPalindrome("world") : "'world' should not be a palindrome";
        assert Main.isPalindrome("") : "empty string should be a palindrome";
        assert Main.isPalindrome("a") : "single character should be a palindrome";

        // Test sum
        assert Main.sum(0, 0) == 0 : "0+0 should be 0";
        assert Main.sum(-5, 5) == 0 : "-5+5 should be 0";
        assert Main.sum(123, 456) == 579 : "123+456 should be 579";

        System.out.println("All tests passed!");
    }
}
