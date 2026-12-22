public class Main {
    // Shared flag that guarantees visibility across threads
    private volatile boolean running = false;

    // Starts the worker thread that loops until running becomes true
    public Thread startWorker() {
        Thread worker = new Thread(() -> {
            System.out.println("Worker started");
            while (!running) {
                // busy‑wait; in real code you'd use wait/notify or higher‑level constructs
                Thread.yield();
            }
            System.out.println("Worker detected flag change, exiting.");
        });
        worker.start();
        return worker;
    }

    // Starts a setter thread that flips the flag after a short pause
    public Thread startSetter() {
        Thread setter = new Thread(() -> {
            try {
                Thread.sleep(100); // simulate work
            } catch (InterruptedException ignored) {}
            System.out.println("Setter toggling flag");
            running = true; // volatile write
        });
        setter.start();
        return setter;
    }

    // Exposes the current flag value for testing
    public boolean isRunning() {
        return running;
    }

    // Allows tests to reset the flag safely
    public void reset() {
        running = false;
    }

    public static void main(String[] args) throws InterruptedException {
        Main demo = new Main();
        Thread worker = demo.startWorker();
        Thread setter = demo.startSetter();
        // Wait for both threads to finish
        worker.join();
        setter.join();
    }
}
