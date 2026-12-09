# Networking Basics in Java (Conceptual Demo)

## Learning aim
Understand the fundamental concepts of networking in Java, such as URLs, hostnames, and ports, without performing real network I/O. Learn how to parse and work with network‑related strings using only the standard library.

## Fundamentals
- **URL** – a textual representation of a resource location (e.g., `http://example.com:8080/path`).
- **Hostname** – the domain name or IP address of a machine.
- **Port** – a numeric identifier of a service on a host (default HTTP port is 80, HTTPS is 443).
- Java provides the `java.net` package for real networking, but the same ideas can be illustrated with plain string manipulation from `java.lang` and `java.util`.

## How the code works
`Main` contains a utility method `parseUrl` that extracts the protocol, host, port (if present) and path from a URL string. It returns a simple `UrlInfo` record. The `main` method demonstrates the parser with a few examples.

## Requirements
- Java 21 (no external libraries).
- Only `java.lang` and `java.util` are used.

## Run the example
```bash
javac -d build src/Main.java
java -cp build Main
```
You should see parsed information printed to the console.

## Run the tests
```bash
javac -d build src/Main.java tests/ExampleTest.java
java -ea -cp build ExampleTest
```
The test harness runs a few assertions and prints `All tests passed!` when successful.

## Expected result
Running the program prints something like:
```
URL: http://example.com:8080/api
  protocol: http
  host: example.com
  port: 8080
  path: /api
```
Running the tests prints:
```
All tests passed!
```

## Try changing it
- Modify `parseUrl` to support default ports when the port component is omitted.
- Add support for query strings (`?key=value`).
- Experiment with IPv6 host syntax (`[2001:db8::1]:443`).

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/java/content/networking@JeMG0gU8IVRBZgczjXmPi.md)
