public class Main {
    /** Simple logging facade interface. */
    public interface Logger {
        void info(String msg);
        void warn(String msg);
        void error(String msg);
    }

    /** Implementation that delegates to java.util.logging.Logger. */
    static class JULLogger implements Logger {
        private final java.util.logging.Logger logger;
        JULLogger(String name) {
            logger = java.util.logging.Logger.getLogger(name);
            // Simple formatter that prints level and message only.
            logger.setUseParentHandlers(false);
            var handler = new java.util.logging.ConsoleHandler();
            handler.setFormatter(new java.util.logging.Formatter() {
                @Override
                public String format(java.util.logging.LogRecord record) {
                    return String.format("[%s] %s%n", record.getLevel(), record.getMessage());
                }
            });
            logger.addHandler(handler);
        }
        @Override public void info(String msg) { logger.info(msg); }
        @Override public void warn(String msg) { logger.warning(msg); }
        @Override public void error(String msg) { logger.severe(msg); }
    }

    /** Very simple logger that writes directly to System.out. */
    static class ConsoleLogger implements Logger {
        @Override public void info(String msg) { System.out.println("[INFO] " + msg); }
        @Override public void warn(String msg) { System.out.println("[WARN] " + msg); }
        @Override public void error(String msg) { System.out.println("[ERROR] " + msg); }
    }

    /** Factory that returns a logger implementation based on a string key. */
    public static Logger createLogger(String type) {
        return switch (type.toLowerCase()) {
            case "jul" -> new JULLogger(Main.class.getName());
            case "console" -> new ConsoleLogger();
            default -> throw new IllegalArgumentException("Unknown logger type: " + type);
        };
    }

    /** Example method that uses the logger facade. */
    public static void runDemo(Logger logger) {
        logger.info("Application started");
        logger.warn("This is a warning");
        logger.error("Something went wrong");
    }

    public static void main(String[] args) {
        // Choose the logger implementation you want to use.
        Logger logger = createLogger("jul");
        runDemo(logger);
    }
}
