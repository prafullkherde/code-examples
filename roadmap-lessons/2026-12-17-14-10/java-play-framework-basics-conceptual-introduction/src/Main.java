public class Main {
    /**
     * Functional interface representing a request handler.
     */
    @FunctionalInterface
    public interface Handler {
        String handle();
    }

    /**
     * Simple router that maps "METHOD path" strings to Handlers.
     */
    public static class Router {
        private final java.util.Map<String, Handler> routes = new java.util.HashMap<>();

        public void addRoute(String method, String path, Handler handler) {
            routes.put(method.toUpperCase() + " " + path, handler);
        }

        public Handler getHandler(String method, String path) {
            return routes.get(method.toUpperCase() + " " + path);
        }
    }

    private static final Router router = new Router();
    private static final String NOT_FOUND = "404 Not Found";

    static {
        // Define some example routes
        router.addRoute("GET", "/hello", () -> "Hello, Play!");
        router.addRoute("GET", "/goodbye", () -> "Goodbye, Play!");
    }

    /**
     * Simulates handling an HTTP request.
     * @param method HTTP method, e.g., "GET"
     * @param path   Request path, e.g., "/hello"
     * @return The response body or a 404 message.
     */
    public static String handleRequest(String method, String path) {
        Handler h = router.getHandler(method, path);
        return (h != null) ? h.handle() : NOT_FOUND;
    }

    /**
     * Demonstration entry point.
     */
    public static void main(String[] args) {
        System.out.println("GET /hello -> " + handleRequest("GET", "/hello"));
        System.out.println("GET /goodbye -> " + handleRequest("GET", "/goodbye"));
        System.out.println("GET /unknown -> " + handleRequest("GET", "/unknown"));
    }
}
