public class ExampleTest {
    public static void main(String[] args) {
        Main m = new Main();
        // Ensure flag starts false
        assert !m.isRunning() : "Flag should start as false";
        // Start threads and wait
        Thread worker = m.startWorker();
        Thread setter = m.startSetter();
        try {
            worker.join();
            setter.join();
        } catch (InterruptedException e) {
            throw new AssertionError("Test interrupted", e);
        }
        // After both threads complete, flag must be true
        assert m.isRunning() : "Flag should be true after setter runs";
        // Reset and verify again
        m.reset();
        assert !m.isRunning() : "Flag should be false after reset";
        System.out.println("All tests passed!");
    }
}
