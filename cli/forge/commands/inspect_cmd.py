from pathlib import Path
import yaml

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

PERMISSION_RISK = {
    "network": "MEDIUM", "network:outbound": "MEDIUM", "network:inbound": "MEDIUM",
    "filesystem": "MEDIUM", "filesystem:read": "LOW", "filesystem:write": "MEDIUM",
    "secrets": "HIGH", "secrets:read": "HIGH", "secrets:write": "HIGH",
    "payments": "HIGH", "payments:read": "HIGH", "payments:write": "HIGH",
}
RISK_ORDER = {"LOW": 0, "MEDIUM": 1, "HIGH": 2}


def permission_to_risk(permission: str) -> str:
    perm = permission.strip().lower()
    if perm in PERMISSION_RISK:
        return PERMISSION_RISK[perm]
    if perm.startswith("network"):
        return "MEDIUM"
    if perm.startswith("filesystem"):
        return "MEDIUM"
    if perm.startswith("secrets") or perm.startswith("payments"):
        return "HIGH"
    return "LOW"


def run(path: str, console: Console) -> None:
    base = Path(path).resolve()
    manifest_path = base / "skill.yaml"
    if not manifest_path.exists():
        console.print("[red]skill.yaml not found. Run 'forge init' first.[/red]")
        raise SystemExit(1)
    data = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) or {}
    perms = data.get("permissions") or []
    if isinstance(perms, str):
        perms = [p.strip() for p in perms.split(",") if p.strip()]
    explained = []
    max_level = "LOW"
    for p in perms:
        r = permission_to_risk(p)
        explained.append((p, r))
        if RISK_ORDER.get(r, 0) > RISK_ORDER.get(max_level, 0):
            max_level = r
    name = data.get("name", "unnamed")
    version = data.get("version", "0.1.0")
    console.print(Panel(f"[bold]{name}[/bold] v{version}", title="Skill", border_style="blue"))
    console.print(f"  [dim]Description:[/dim] {data.get('description') or '(none)'}")
    console.print(f"  [dim]Author:[/dim] {data.get('author') or '(none)'}")
    console.print(f"  [dim]Entrypoint:[/dim] {data.get('entrypoint') or '(none)'}")
    risk_style = {"LOW": "green", "MEDIUM": "yellow", "HIGH": "red"}.get(max_level, "white")
    console.print(f"  [dim]Overall risk:[/dim] [{risk_style}]{max_level}[/{risk_style}]")
    if explained:
        table = Table(title="Permissions")
        table.add_column("Permission", style="cyan")
        table.add_column("Risk", style="magenta")
        for p, r in explained:
            rs = {"LOW": "green", "MEDIUM": "yellow", "HIGH": "red"}.get(r, "white")
            table.add_row(p, f"[{rs}]{r}[/{rs}]")
        console.print(table)
    else:
        console.print("[dim]No permissions declared.[/dim]")
