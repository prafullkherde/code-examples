public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions when running: java -ea -cp build ExampleTest
        assert Main.isBazelTarget("//src:main") : "Valid label should return true";
        assert Main.isBazelTarget("//app/utils:Helper") : "Valid label with capital letters";
        assert !Main.isBazelTarget("src:main") : "Missing leading slashes should be false";
        assert !Main.isBazelTarget("//:main") : "Empty path should be false";
        assert !Main.isBazelTarget("//src:") : "Empty target should be false";
        assert !Main.isBazelTarget("//src:main:extra") : "Multiple colons should be false";
        System.out.println("All tests passed!");
    }
}
