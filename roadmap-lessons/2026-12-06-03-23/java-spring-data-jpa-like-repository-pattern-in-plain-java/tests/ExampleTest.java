import java.util.*;

public class ExampleTest {
    public static void main(String[] args) {
        // Set up repository
        Main.CrudRepository<Main.User, Long> repo = new Main.InMemoryCrudRepository<>(Main.User::getId);

        // Test save and findById
        Main.User alice = new Main.User(1L, "Alice");
        repo.save(alice);
        assert repo.findById(1L).isPresent() : "Alice should be present";
        assert repo.findById(1L).get().getName().equals("Alice") : "Name should be Alice";

        // Test findAll
        repo.save(new Main.User(2L, "Bob"));
        List<Main.User> all = repo.findAll();
        assert all.size() == 2 : "There should be two users";

        // Test deleteById
        repo.deleteById(1L);
        assert repo.findById(1L).isEmpty() : "Alice should be deleted";
        assert repo.findAll().size() == 1 : "Only Bob should remain";

        System.out.println("All tests passed!");
    }
}
