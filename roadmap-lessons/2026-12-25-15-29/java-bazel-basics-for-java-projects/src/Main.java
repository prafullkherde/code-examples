public class Main {
    /**
     * Checks whether the given string is a valid Bazel label of the form "//path:target".
     * This is a very small subset of Bazel's full label grammar, sufficient for a beginner lesson.
     *
     * @param label the label string to validate
     * @return true if the label matches the pattern, false otherwise
     */
    public static boolean isBazelTarget(String label) {
        if (label == null) return false;
        // Must start with "//"
        if (!label.startsWith("//")) return false;
        int colonIndex = label.indexOf(':');
        // Must contain exactly one colon after the leading slashes
        if (colonIndex <= 2) return false; // colon must come after some path
        if (colonIndex != label.lastIndexOf(':')) return false; // only one colon
        String pathPart = label.substring(2, colonIndex);
        String targetPart = label.substring(colonIndex + 1);
        // Path and target must be non‑empty and contain only letters, digits, '_' or '/'
        if (pathPart.isEmpty() || targetPart.isEmpty()) return false;
        if (!pathPart.matches("[a-zA-Z0-9_/]+")) return false;
        if (!targetPart.matches("[a-zA-Z0-9_]+")) return false;
        return true;
    }

    public static void main(String[] args) {
        String label = "//src:main";
        if (isBazelTarget(label)) {
            System.out.println("Label " + label + " is a valid Bazel target.");
        } else {
            System.out.println("Label " + label + " is NOT a valid Bazel target.");
        }
    }
}
