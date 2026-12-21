public class ExampleTest {
    public static void main(String[] args) {
        testNumericAndString();
        testNullHandling();
        testMissingParams();
        System.out.println("All tests passed!");
    }

    private static void testNumericAndString() {
        Main.QueryBuilder qb = new Main.QueryBuilder("SELECT * FROM t WHERE a = ? AND b = ?");
        qb.setParam(1, 10);
        qb.setParam(2, "text");
        String sql = qb.build();
        // Expected: SELECT * FROM t WHERE a = 10 AND b = 'text'
        assert sql.equals("SELECT * FROM t WHERE a = 10 AND b = 'text'") : "Numeric/String test failed";
    }

    private static void testNullHandling() {
        Main.QueryBuilder qb = new Main.QueryBuilder("INSERT INTO t (col) VALUES (?)");
        qb.setParam(1, null);
        String sql = qb.build();
        // Expected: INSERT INTO t (col) VALUES (NULL)
        assert sql.equals("INSERT INTO t (col) VALUES (NULL)") : "Null handling test failed";
    }

    private static void testMissingParams() {
        Main.QueryBuilder qb = new Main.QueryBuilder("SELECT ? FROM dual");
        // No param set; placeholder should stay as '?'
        String sql = qb.build();
        assert sql.equals("SELECT ? FROM dual") : "Missing param test failed";
    }
}
