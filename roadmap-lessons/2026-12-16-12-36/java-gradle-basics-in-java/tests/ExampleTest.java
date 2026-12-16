public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions.
        assert true;
        Main.BuildEngine engine = Main.createSampleEngine();
        engine.run("jar");
        java.util.List<String> order = engine.getExecutionOrder();
        // Expected order: clean -> compile -> jar
        assert order.size() == 3;
        assert "clean".equals(order.get(0));
        assert "compile".equals(order.get(1));
        assert "jar".equals(order.get(2));
        System.out.println("All tests passed.");
    }
}
