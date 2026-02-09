import httpx

from rich.console import Console
from rich.table import Table


def run(query: str, registry: str, console: Console) -> None:
    url = f"{registry.rstrip('/')}/skills"
    try:
        with httpx.Client(timeout=10.0) as client:
            r = client.get(url)
            r.raise_for_status()
            skills = r.json()
    except httpx.ConnectError:
        console.print(f"[red]Could not reach registry at {registry}. Is the API running?[/red]")
        raise SystemExit(1)
    except httpx.HTTPStatusError as e:
        console.print(f"[red]Search failed: {e.response.status_code}[/red]")
        raise SystemExit(1)
    if query:
        q = query.lower()
        skills = [s for s in skills if q in (s.get("name") or "").lower() or q in (s.get("slug") or "").lower() or q in (s.get("description") or "").lower()]
    if not skills:
        console.print("[dim]No skills found.[/dim]")
        return
    table = Table(title="Skills")
    table.add_column("Slug", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Risk", style="yellow")
    table.add_column("Installs")
    for s in skills:
        table.add_row(
            s.get("slug", "?"),
            s.get("name", "?"),
            s.get("risk_score", "LOW"),
            str(s.get("installs", 0)),
        )
    console.print(table)
