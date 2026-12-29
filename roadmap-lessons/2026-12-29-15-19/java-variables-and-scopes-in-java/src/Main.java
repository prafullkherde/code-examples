public class Main {
    // Class (static) variable – shared by all instances and methods
    private static int classCounter = 0;

    // Instance variable – each object has its own copy
    private int instanceId = 0;

    // Demonstrates static variable usage
    public static String classVariableDemo() {
        classCounter++;
        return "Class variable demo: counter = " + classCounter;
    }

    // Demonstrates instance variable usage
    public String instanceVariableDemo() {
        instanceId++;
        return "Instance variable demo: id = " + instanceId;
    }

    // Demonstrates local variables, block scope and shadowing
    public static String localAndBlockScopeDemo() {
        int x = 5; // outer/local variable
        StringBuilder sb = new StringBuilder();
        sb.append("outer=").append(x).append(", ");
        if (true) {
            int xShadow = 10; // new variable that shadows outer x within this block
            sb.append("inner=").append(xShadow).append(", ");
        }
        sb.append("after block=").append(x);
        return "Local and block scope demo: " + sb.toString();
    }

    // Main method to demonstrate the concepts
    public static void main(String[] args) {
        System.out.println(classVariableDemo()); // 1
        System.out.println(classVariableDemo()); // 2
        Main obj1 = new Main();
        System.out.println(obj1.instanceVariableDemo()); // 1
        Main obj2 = new Main();
        System.out.println(obj2.instanceVariableDemo()); // 1 (separate instance)
        System.out.println(localAndBlockScopeDemo());
    }
}
