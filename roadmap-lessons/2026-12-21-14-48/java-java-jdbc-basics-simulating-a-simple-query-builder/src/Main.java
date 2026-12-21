import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

public class Main {
    /**
     * Simple helper that mimics a very small part of JDBC's PreparedStatement.
     * It replaces '?' placeholders with provided values.
     */
    public static class QueryBuilder {
        private final String template;
        private final List<Object> params = new ArrayList<>();

        public QueryBuilder(String sqlTemplate) {
            this.template = Objects.requireNonNull(sqlTemplate);
        }

        /**
         * Sets a parameter at a 1‑based index.
         */
        public void setParam(int index, Object value) {
            if (index < 1) {
                throw new IllegalArgumentException("Index must be >= 1");
            }
            // Ensure list size
            while (params.size() < index) {
                params.add(null);
            }
            params.set(index - 1, value);
        }

        /**
         * Builds the final SQL string by replacing each '?' with the string
         * representation of the stored parameter. Strings are quoted, null becomes NULL.
         */
        public String build() {
            StringBuilder result = new StringBuilder();
            int paramPos = 0;
            for (int i = 0; i < template.length(); i++) {
                char c = template.charAt(i);
                if (c == '?' && paramPos < params.size()) {
                    Object val = params.get(paramPos++);
                    result.append(renderValue(val));
                } else {
                    result.append(c);
                }
            }
            return result.toString();
        }

        private String renderValue(Object val) {
            if (val == null) {
                return "NULL";
            }
            if (val instanceof String) {
                return "'" + ((String) val).replace("'", "''") + "'";
            }
            // For primitive wrappers we rely on toString()
            return val.toString();
        }
    }

    public static void main(String[] args) {
        QueryBuilder builder = new QueryBuilder("SELECT * FROM users WHERE id = ? AND status = ?");
        builder.setParam(1, 42);
        builder.setParam(2, "active");
        System.out.println(builder.build());
    }
}
