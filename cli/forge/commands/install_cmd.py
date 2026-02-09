import httpx

from rich.console import Console
from rich.panel import Panel


def run(slug: str, registry: str, console: Console) -> None:
    url = f"{registry.rstrip('/')}/skills/{slug}/install"
    try:
        with httpx.Client(timeout=10.0) as client:
            r = client.post(url)
            r.raise_for_status()
            out = r.json()
    except httpx.ConnectError:
        console.print(f"[red]Could not reach registry at {registry}. Is the API running?[/red]")
        raise SystemExit(1)
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            console.print(f"[red]Skill '{slug}' not found.[/red]")
        else:
            console.print(f"[red]Install failed: {e.response.status_code}[/red]")
        raise SystemExit(1)
    console.print(Panel(
        f"Installed [bold]{out.get('name')}[/bold] ([cyan]{out.get('slug')}[/cyan])\n"
        f"Install count: {out.get('installs', 0)}",
        title="Installed",
        border_style="green",
    ))
