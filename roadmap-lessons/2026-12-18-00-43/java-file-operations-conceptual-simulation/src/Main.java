public class Main {
    // A very small in‑memory representation of a file system.
    private static final java.util.Map<String, String> VIRTUAL_FS = new java.util.HashMap<>();

    /**
     * Simulates writing text to a file.
     * @param path    virtual file path
     * @param content text to store
     */
    public static void writeFile(String path, String content) {
        if (path == null) throw new IllegalArgumentException("path cannot be null");
        // Allow content to be null – it represents an empty file.
        VIRTUAL_FS.put(path, content);
    }

    /**
     * Simulates reading text from a file.
     * @param path virtual file path
     * @return stored content or null if the file does not exist
     */
    public static String readFile(String path) {
        if (path == null) throw new IllegalArgumentException("path cannot be null");
        return VIRTUAL_FS.get(path);
    }

    /**
     * Checks whether a virtual file exists.
     * @param path virtual file path
     * @return true if the path is present in the virtual file system
     */
    public static boolean fileExists(String path) {
        if (path == null) throw new IllegalArgumentException("path cannot be null");
        return VIRTUAL_FS.containsKey(path);
    }

    public static void main(String[] args) {
        String path = "/tmp/example.txt";
        String content = "Hello, virtual file!";
        System.out.println("Writing to " + path);
        writeFile(path, content);
        String read = readFile(path);
        System.out.println("Read content: " + read);
        System.out.println("File '" + path + "' exists: " + fileExists(path));
    }
}
