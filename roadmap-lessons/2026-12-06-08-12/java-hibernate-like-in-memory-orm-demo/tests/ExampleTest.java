import java.util.*;

public class ExampleTest {
    public static void main(String[] args) {
        // Enable assertions
        assert true : "Assertions must be enabled with -ea";

        // Start with a clean repository
        Main.clearRepository();
        UserRepository repo = Main.repository;

        // Test saving a new user
        User bob = new User(2L, "Bob", "bob@example.com");
        repo.save(bob);
        Optional<User> optBob = repo.findById(2L);
        assert optBob.isPresent() : "Bob should be present after save";
        assert optBob.get().getName().equals("Bob") : "Name should match";
        assert optBob.get().getEmail().equals("bob@example.com") : "Email should match";

        // Test updating existing user
        bob.setEmail("bob@newdomain.com");
        repo.save(bob);
        Optional<User> updatedBob = repo.findById(2L);
        assert updatedBob.isPresent() && updatedBob.get().getEmail().equals("bob@newdomain.com")
                : "Email should be updated";

        // Test finding a non‑existent user
        Optional<User> missing = repo.findById(999L);
        assert missing.isEmpty() : "No user should be found for unknown id";

        System.out.println("All tests passed!");
    }
}
