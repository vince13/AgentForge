from pathlib import Path

from rich.console import Console
from rich.panel import Panel

EXAMPLE_MANIFEST = """name: send_email
version: 0.1.0
description: Send transactional emails
author: vincent
entrypoint: send_email.py

permissions:
  - network:outbound
  - secrets:read
  - filesystem:write:/tmp
"""

EXAMPLE_ENTRYPOINT = '''"""Example skill entrypoint."""
# Your skill logic here.
def run():
    print("Hello from send_email skill")
'''

def run(path: str, console: Console) -> None:
    base = Path(path).resolve()
    base.mkdir(parents=True, exist_ok=True)
    manifest_path = base / "skill.yaml"
    if manifest_path.exists():
        console.print("[yellow]skill.yaml already exists, skipping.[/yellow]")
    else:
        manifest_path.write_text(EXAMPLE_MANIFEST, encoding="utf-8")
        console.print(f"[green]Created {manifest_path}[/green]")
    entrypoint_name = "send_email.py"
    entrypath = base / entrypoint_name
    if not entrypath.exists():
        entrypath.write_text(EXAMPLE_ENTRYPOINT, encoding="utf-8")
        console.print(f"[green]Created {entrypath}[/green]")
    console.print(Panel(
        "Run [bold]forge inspect[/bold] to see permissions and risk.\n"
        "Run [bold]forge publish[/bold] to publish to the registry.",
        title="Next steps",
        border_style="blue",
    ))
