public class Main {
    /** Simple functional interface representing a build task. */
    @FunctionalInterface
    public interface Task {
        void execute();
    }

    /**
     * Minimal build engine that stores tasks and their dependencies.
     * It can run a task by name, automatically executing prerequisite tasks first.
     */
    public static class BuildEngine {
        private final java.util.Map<String, Task> tasks = new java.util.HashMap<>();
        private final java.util.Map<String, java.util.List<String>> deps = new java.util.HashMap<>();
        private final java.util.Set<String> visited = new java.util.HashSet<>();
        private final java.util.List<String> executionOrder = new java.util.ArrayList<>();

        /** Register a task with its optional dependencies. */
        public void addTask(String name, Task task, String... dependsOn) {
            if (tasks.containsKey(name)) {
                throw new IllegalArgumentException("Task already exists: " + name);
            }
            tasks.put(name, task);
            deps.put(name, java.util.List.of(dependsOn));
        }

        /** Execute a task by name, respecting dependencies. */
        public void run(String name) {
            visited.clear();
            executionOrder.clear();
            runInternal(name);
        }

        private void runInternal(String name) {
            if (!tasks.containsKey(name)) {
                throw new IllegalArgumentException("Unknown task: " + name);
            }
            if (visited.contains(name)) {
                // Already processed in this run – avoid infinite loops.
                return;
            }
            // Detect circular dependency.
            visited.add(name);
            for (String dep : deps.getOrDefault(name, java.util.Collections.emptyList())) {
                if (dep.equals(name) || visited.contains(dep) && !executionOrder.contains(dep)) {
                    throw new IllegalStateException("Circular dependency detected involving " + name + " and " + dep);
                }
                runInternal(dep);
            }
            // Execute the task after its dependencies.
            tasks.get(name).execute();
            executionOrder.add(name);
            visited.remove(name);
        }

        /** Return the order in which tasks were executed during the last run. */
        public java.util.List<String> getExecutionOrder() {
            return java.util.Collections.unmodifiableList(executionOrder);
        }
    }

    /** Demonstration entry point. */
    public static void main(String[] args) {
        BuildEngine engine = new BuildEngine();
        engine.addTask("clean", () -> System.out.println("Running task: clean"));
        engine.addTask("compile", () -> System.out.println("Running task: compile"), "clean");
        engine.addTask("jar", () -> System.out.println("Running task: jar"), "compile");

        engine.run("jar");
        System.out.println("Build finished.");
    }

    /** Helper method used by the tests to create a pre‑configured engine. */
    public static BuildEngine createSampleEngine() {
        BuildEngine engine = new BuildEngine();
        engine.addTask("clean", () -> {});
        engine.addTask("compile", () -> {}, "clean");
        engine.addTask("jar", () -> {}, "compile");
        return engine;
    }
}
