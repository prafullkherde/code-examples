import java.util.*;

/**
 * Demonstrates a tiny Spring‑Data‑JPA‑like repository using only the Java standard library.
 */
public class Main {
    // ---------- Entity ----------
    public static class User {
        private Long id;
        private String name;
        public User(Long id, String name) {
            this.id = id;
            this.name = name;
        }
        public Long getId() { return id; }
        public String getName() { return name; }
        @Override
        public String toString() {
            return "User{id=" + id + ", name='" + name + "'}";
        }
    }

    // ---------- Repository interface ----------
    public interface CrudRepository<T, ID> {
        T save(T entity);
        Optional<T> findById(ID id);
        List<T> findAll();
        void deleteById(ID id);
    }

    // ---------- In‑memory implementation ----------
    public static class InMemoryCrudRepository<T, ID> implements CrudRepository<T, ID> {
        private final Map<ID, T> store = new HashMap<>();
        private final java.util.function.Function<T, ID> idGetter;
        public InMemoryCrudRepository(java.util.function.Function<T, ID> idGetter) {
            this.idGetter = idGetter;
        }
        @Override
        public T save(T entity) {
            ID id = idGetter.apply(entity);
            store.put(id, entity);
            return entity;
        }
        @Override
        public Optional<T> findById(ID id) {
            return Optional.ofNullable(store.get(id));
        }
        @Override
        public List<T> findAll() {
            return new ArrayList<>(store.values());
        }
        @Override
        public void deleteById(ID id) {
            store.remove(id);
        }
    }

    // ---------- Demo ----------
    public static void main(String[] args) {
        // Create a repository for User, using User::getId to extract the key.
        CrudRepository<User, Long> userRepo = new InMemoryCrudRepository<>(User::getId);

        // Save some users
        userRepo.save(new User(1L, "Alice"));
        userRepo.save(new User(2L, "Bob"));

        // Retrieve and print all users
        System.out.println("All users in repository:");
        for (User u : userRepo.findAll()) {
            System.out.println(u);
        }
    }
}
