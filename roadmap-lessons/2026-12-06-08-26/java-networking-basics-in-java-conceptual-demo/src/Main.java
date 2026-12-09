import java.util.*;

public class Main {
    /**
     * Simple record holding URL components.
     */
    public static record UrlInfo(String protocol, String host, int port, String path) {}

    /**
     * Parses a URL string of the form protocol://host[:port]/path.
     * If the port is omitted, -1 is returned.
     */
    public static UrlInfo parseUrl(String url) {
        // Basic validation
        if (url == null) throw new IllegalArgumentException("url cannot be null");
        int protoEnd = url.indexOf("://");
        if (protoEnd == -1) throw new IllegalArgumentException("Missing protocol separator");
        String protocol = url.substring(0, protoEnd);
        int hostStart = protoEnd + 3; // skip "://"
        int pathStart = url.indexOf('/', hostStart);
        String hostPort;
        String path;
        if (pathStart == -1) {
            hostPort = url.substring(hostStart);
            path = "";
        } else {
            hostPort = url.substring(hostStart, pathStart);
            path = url.substring(pathStart);
        }
        String host;
        int port = -1;
        int colonIdx = hostPort.lastIndexOf(':');
        if (colonIdx != -1 && colonIdx != hostPort.length() - 1) {
            host = hostPort.substring(0, colonIdx);
            String portStr = hostPort.substring(colonIdx + 1);
            try {
                port = Integer.parseInt(portStr);
            } catch (NumberFormatException e) {
                throw new IllegalArgumentException("Invalid port: " + portStr);
            }
        } else {
            host = hostPort;
        }
        return new UrlInfo(protocol, host, port, path);
    }

    public static void main(String[] args) {
        String[] examples = {
            "http://example.com:8080/api",
            "https://openai.com",
            "ftp://ftp.example.org/files"
        };
        for (String url : examples) {
            UrlInfo info = parseUrl(url);
            System.out.println("URL: " + url);
            System.out.println("  protocol: " + info.protocol());
            System.out.println("  host: " + info.host());
            System.out.println("  port: " + (info.port() == -1 ? "(none)" : info.port()));
            System.out.println("  path: " + (info.path().isEmpty() ? "(none)" : info.path()));
        }
    }
}
