import typer
from rich.console import Console

from forge.commands import init_cmd, inspect_cmd, publish_cmd, search_cmd, install_cmd

app = typer.Typer(
    name="forge",
    help="Registry and trust layer for AI agent skills.",
    add_completion=False,
)
console = Console()


@app.command()
def init(
    path: str = typer.Argument(".", help="Directory to scaffold (default: current)"),
):
    """Scaffold a skill.yaml and example code."""
    init_cmd.run(path, console=console)


@app.command()
def inspect(
    path: str = typer.Argument(".", help="Directory containing skill.yaml"),
):
    """Show permissions and risk score for the skill in this directory."""
    inspect_cmd.run(path, console=console)


@app.command()
def publish(
    path: str = typer.Argument(".", help="Directory containing skill.yaml"),
    registry: str = typer.Option("http://localhost:8000", "--registry", "-r", help="Registry API URL"),
):
    """Publish the skill to the registry."""
    publish_cmd.run(path, registry=registry, console=console)


@app.command()
def search(
    query: str = typer.Argument("", help="Search query (optional)"),
    registry: str = typer.Option("http://localhost:8000", "--registry", "-r", help="Registry API URL"),
):
    """List or search skills in the registry."""
    search_cmd.run(query, registry=registry, console=console)


@app.command()
def install(
    slug: str = typer.Argument(..., help="Skill slug to install (e.g. send-email)"),
    registry: str = typer.Option("http://localhost:8000", "--registry", "-r", help="Registry API URL"),
):
    """Record an install for a skill (increments install count)."""
    install_cmd.run(slug, registry=registry, console=console)


if __name__ == "__main__":
    app()
