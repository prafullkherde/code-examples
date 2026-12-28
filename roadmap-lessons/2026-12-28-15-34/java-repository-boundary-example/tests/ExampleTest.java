public class ExampleTest {
    public static void main(String[] args) {
        Main.ItemRepository repo = new Main.ItemRepository();
        // Test normal addition
        assert repo.add(new Main.Item(1, "Alpha")) : "Should add first item";
        assert repo.size() == 1 : "Size should be 1";
        // Test duplicate id rejection
        assert !repo.add(new Main.Item(1, "Beta")) : "Duplicate id must be rejected";
        assert repo.size() == 1 : "Size remains 1 after duplicate";
        // Test capacity limit (MAX_CAPACITY = 2)
        assert repo.add(new Main.Item(2, "Gamma")) : "Second item should be added";
        assert repo.size() == 2 : "Size should be 2";
        assert !repo.add(new Main.Item(3, "Delta")) : "Third item exceeds capacity";
        // Test invalid name
        assert !repo.add(new Main.Item(4, "")) : "Empty name must be rejected";
        // Test findById
        Main.Item item = repo.findById(2);
        assert item != null : "Item with id 2 must be found";
        assert item.getId() == 2 : "Found item id must be 2";
        assert java.util.Objects.equals(item.getName(), "Gamma") : "Found item name must be Gamma";
        System.out.println("All tests passed!");
    }
}
