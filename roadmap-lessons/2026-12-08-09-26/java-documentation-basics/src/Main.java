public class Main {
    /**
     * Returns a short help message that explains how to use this program.
     * Keeping the help text in a method makes it easy to test and keep up‑to‑date.
     */
    public static String getHelp() {
        StringBuilder sb = new StringBuilder();
        sb.append("Usage: java Main [message]\n");
        sb.append("If a message is provided, it will be printed back.");
        return sb.toString();
    }

    public static void main(String[] args) {
        if (args.length == 0) {
            System.out.println(getHelp());
        } else {
            System.out.println(args[0]);
        }
    }
}
