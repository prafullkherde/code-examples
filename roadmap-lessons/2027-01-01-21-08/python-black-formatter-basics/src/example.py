def format_code(source: str) -> str:
    """Return a simplified, Black‑style formatted version of *source*.

    This mock formatter only normalises:
    * Indentation to 4 spaces
    * Double quotes for string literals
    * Removes trailing spaces
    * Ensures a single blank line at the end
    It is **not** a full replacement for the real Black package.
    """
    # Strip leading/trailing whitespace and split into lines
    lines = source.strip().splitlines()
    formatted_lines = []
    for line in lines:
        # Replace tabs with 4 spaces
        line = line.replace("\t", "    ")
        # Replace single quotes with double quotes for simple string literals
        line = line.replace("'", '"')
        # Remove trailing spaces
        line = line.rstrip()
        formatted_lines.append(line)
    # Join with newline and ensure a single trailing newline
    return "\n".join(formatted_lines) + "\n"

if __name__ == "__main__":
    messy_code = """
    def greet(name: str) -> str:
\treturn f'Hello, {name}!'
    """
    print("Formatted code:")
    print(format_code(messy_code))
