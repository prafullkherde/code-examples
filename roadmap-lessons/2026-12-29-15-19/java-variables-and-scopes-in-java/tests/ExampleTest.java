public class ExampleTest {
    public static void main(String[] args) {
        // Test static variable increments correctly
        String first = Main.classVariableDemo();
        assert first.equals("Class variable demo: counter = 1") : "First call failed";
        String second = Main.classVariableDemo();
        assert second.equals("Class variable demo: counter = 2") : "Second call failed";

        // Test instance variable is independent per object
        Main a = new Main();
        Main b = new Main();
        String aFirst = a.instanceVariableDemo();
        String bFirst = b.instanceVariableDemo();
        assert aFirst.equals("Instance variable demo: id = 1") : "Instance a first failed";
        assert bFirst.equals("Instance variable demo: id = 1") : "Instance b first failed";
        String aSecond = a.instanceVariableDemo();
        assert aSecond.equals("Instance variable demo: id = 2") : "Instance a second failed";

        // Test local and block scope output
        String scopeResult = Main.localAndBlockScopeDemo();
        assert scopeResult.equals("Local and block scope demo: outer=5, inner=10, after block=5")
            : "Scope demo failed: " + scopeResult;

        System.out.println("All tests passed!");
    }
}
