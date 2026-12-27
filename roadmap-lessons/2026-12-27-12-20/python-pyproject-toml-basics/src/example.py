import tomllib

# A minimal pyproject.toml content used for the lesson.
PYPROJECT_TOML = """
[project]
name = "example-project"
version = "0.1.0"
"""

def load_project_metadata() -> tuple[str, str]:
    """Parse the embedded pyproject.toml and return (name, version).

    Returns:
        A tuple containing the project name and version strings.
    """
    # tomllib.loads parses a TOML string into a dict.
    data = tomllib.loads(PYPROJECT_TOML)
    project = data.get("project", {})
    name = project.get("name", "")
    version = project.get("version", "")
    return name, version

if __name__ == "__main__":
    name, version = load_project_metadata()
    print(f"Project name: {name}")
    print(f"Project version: {version}")
