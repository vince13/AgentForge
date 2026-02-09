from pathlib import Path
import yaml
import httpx

from rich.console import Console
from rich.panel import Panel


def run(path: str, registry: str, console: Console) -> None:
    base = Path(path).resolve()
    manifest_path = base / "skill.yaml"
    if not manifest_path.exists():
        console.print("[red]skill.yaml not found. Run 'forge init' first.[/red]")
        raise SystemExit(1)
    data = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) or {}
    perms = data.get("permissions") or []
    if isinstance(perms, str):
        perms = [p.strip() for p in perms.split(",") if p.strip()]
    payload = {
        "name": data.get("name", "unnamed"),
        "version": data.get("version", "0.1.0"),
        "description": data.get("description"),
        "author": data.get("author"),
        "entrypoint": data.get("entrypoint"),
        "permissions": perms,
        "manifest": data,
    }
    url = f"{registry.rstrip('/')}/skills/publish"
    try:
        with httpx.Client(timeout=10.0) as client:
            r = client.post(url, json=payload)
            r.raise_for_status()
            out = r.json()
    except httpx.ConnectError:
        console.print(f"[red]Could not reach registry at {registry}. Is the API running?[/red]")
        raise SystemExit(1)
    except httpx.HTTPStatusError as e:
        console.print(f"[red]Publish failed: {e.response.status_code} {e.response.text}[/red]")
        raise SystemExit(1)
    slug = out.get("slug", "?")
    console.print(Panel(
        f"Published [bold]{out.get('name')}[/bold] as [cyan]{slug}[/cyan]\n"
        f"Risk: [bold]{out.get('risk_score', 'LOW')}[/bold]\n"
        f"View: {registry.rstrip('/')}/skills/{slug}",
        title="Published",
        border_style="green",
    ))
