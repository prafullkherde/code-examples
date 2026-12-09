// Simple assertions for the OOP demo.
public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions when running: java -ea -cp build ExampleTest
        Main.Dog dog = new Main.Dog("Rex");
        Main.Cat cat = new Main.Cat("Milo");

        // Test polymorphic method output
        assert Main.animalSound(dog).equals("Rex says: Woof!") : "Dog sound incorrect";
        assert Main.animalSound(cat).equals("Milo says: Meow!") : "Cat sound incorrect";

        // Test encapsulation – name field is private, accessible via getter
        assert dog.getName().equals("Rex") : "Dog name getter failed";
        assert cat.getName().equals("Milo") : "Cat name getter failed";

        // Direct inheritance check – Dog is an Animal
        Main.Animal animalRef = dog;
        assert animalRef.speak().equals("Woof!") : "Polymorphic speak failed for Dog";

        System.out.println("All tests passed!");
    }
}
