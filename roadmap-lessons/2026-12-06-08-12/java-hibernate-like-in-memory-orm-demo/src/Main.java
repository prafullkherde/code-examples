import java.util.*;

// Simple entity representing a user table
class User {
    private Long id;
    private String name;
    private String email;

    public User(Long id, String name, String email) {
        this.id = id;
        this.name = name;
        this.email = email;
    }

    public Long getId() { return id; }
    public String getName() { return name; }
    public String getEmail() { return email; }

    public void setName(String name) { this.name = name; }
    public void setEmail(String email) { this.email = email; }

    @Override
    public String toString() {
        return "User{id=" + id + ", name='" + name + "', email='" + email + "'}";
    }
}

// Repository that mimics a very tiny subset of Hibernate's Session/EntityManager
class UserRepository {
    private final List<User> store = new ArrayList<>();

    // Save a new user or update an existing one based on id
    public void save(User user) {
        Objects.requireNonNull(user, "user must not be null");
        // If a user with the same id exists, replace it (update)
        for (int i = 0; i < store.size(); i++) {
            if (Objects.equals(store.get(i).getId(), user.getId())) {
                store.set(i, user);
                return;
            }
        }
        // otherwise add as new
        store.add(user);
    }

    // Find a user by primary key
    public Optional<User> findById(Long id) {
        for (User u : store) {
            if (Objects.equals(u.getId(), id)) {
                return Optional.of(u);
            }
        }
        return Optional.empty();
    }
}

public class Main {
    // Exposed for the test class
    static UserRepository repository = new UserRepository();

    public static void main(String[] args) {
        User alice = new User(1L, "Alice", "alice@example.com");
        repository.save(alice);
        System.out.println("Saved user: " + alice);

        Optional<User> maybeUser = repository.findById(1L);
        if (maybeUser.isPresent()) {
            System.out.println("Found user: " + maybeUser.get());
        } else {
            System.out.println("User not found");
        }
    }

    // Helper methods used by tests
    public static void clearRepository() {
        repository = new UserRepository();
    }
}
