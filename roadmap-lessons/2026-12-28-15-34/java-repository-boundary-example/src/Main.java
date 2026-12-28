public class Main {
    // Simple domain object
    public static class Item {
        private final int id;
        private final String name;
        public Item(int id, String name) {
            this.id = id;
            this.name = name;
        }
        public int getId() { return id; }
        public String getName() { return name; }
        @Override
        public String toString() {
            return "Item{id=" + id + ", name='" + name + "'}";
        }
    }

    // Repository with boundary checks
    public static class ItemRepository {
        private static final int MAX_CAPACITY = 2;
        private final java.util.List<Item> store = new java.util.ArrayList<>();

        // Adds an item if it respects the boundaries
        public boolean add(Item item) {
            if (item == null) return false;
            if (item.getName() == null || item.getName().isEmpty()) return false;
            if (store.size() >= MAX_CAPACITY) return false;
            // enforce unique id
            for (Item existing : store) {
                if (existing.getId() == item.getId()) {
                    return false;
                }
            }
            store.add(item);
            return true;
        }

        // Finds an item by id or returns null
        public Item findById(int id) {
            for (Item item : store) {
                if (item.getId() == id) {
                    return item;
                }
            }
            return null;
        }

        public int size() {
            return store.size();
        }
    }

    public static void main(String[] args) {
        ItemRepository repo = new ItemRepository();
        System.out.println("Added item 1: " + repo.add(new Item(1, "First")));
        System.out.println("Added duplicate id: " + repo.add(new Item(1, "Duplicate")));
        System.out.println("Added too many items: " + repo.add(new Item(2, "Second")));
        System.out.println("Added over capacity: " + repo.add(new Item(3, "Third")));
        Item found = repo.findById(2);
        System.out.println("Found item 2: " + found);
    }
}
