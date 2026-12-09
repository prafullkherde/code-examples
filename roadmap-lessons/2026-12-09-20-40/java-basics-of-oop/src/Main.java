// Demonstrates basic OOP concepts: encapsulation, inheritance, and polymorphism.
public class Main {
    // Base class
    static class Animal {
        private final String name;
        public Animal(String name) {
            this.name = name;
        }
        public String getName() {
            return name;
        }
        // Default sound – subclasses override this.
        public String speak() {
            return "..."; // silence
        }
    }

    // Subclass Dog overrides speak()
    static class Dog extends Animal {
        public Dog(String name) {
            super(name);
        }
        @Override
        public String speak() {
            return "Woof!";
        }
    }

    // Subclass Cat overrides speak()
    static class Cat extends Animal {
        public Cat(String name) {
            super(name);
        }
        @Override
        public String speak() {
            return "Meow!";
        }
    }

    // Helper that shows polymorphic dispatch.
    public static String animalSound(Animal a) {
        return a.getName() + " says: " + a.speak();
    }

    public static void main(String[] args) {
        Animal dog = new Dog("Buddy");
        Animal cat = new Cat("Whiskers");
        System.out.println(animalSound(dog));
        System.out.println(animalSound(cat));
    }
}
