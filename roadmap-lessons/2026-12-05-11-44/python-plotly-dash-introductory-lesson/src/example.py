def build_layout() -> str:
    """Return a simple HTML layout string.

    In a real Dash app this would be a tree of dash_html_components
    and dash_core_components objects. Here we keep it simple and
    return a static string so the example works without external
    packages.
    """
    layout = (
        "<div>\n"
        "  <h1>My First Dash‑Like App</h1>\n"
        "  <p>Welcome to a simulated Dash layout.</p>\n"
        "</div>"
    )
    return layout


def run_app() -> None:
    """Simulate running a Dash app.

    The function prints the layout to the console and explains that
    a real Dash server would be started here.
    """
    print("--- Dashboard Layout ---")
    print(build_layout())
    print("\n[NOTE] In a real Dash app this would be served by a Flask/Werkzeug server.")


if __name__ == "__main__":
    run_app()
