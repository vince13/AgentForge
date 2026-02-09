# AgentForge (CLI)

Registry and trust layer for AI agent skills. This repo is the **public home** for the **agentforge-cli** package (PyPI).

## Install

```bash
pip install agentforge-cli
```

## Use

The command is **forge**:

```bash
forge init              # scaffold a skill (skill.yaml + example)
forge inspect           # show permissions and risk
forge publish           # publish to a registry
forge search            # list skills
forge install <slug>    # record an install
```

Point at your registry with `-r` / `--registry`:

```bash
forge publish -r https://your-registry-url.com
forge search -r https://your-registry-url.com
```

See **[cli/README.md](cli/README.md)** for more detail and what the registry URL is.

## Links

- **PyPI:** [agentforge-cli](https://pypi.org/project/agentforge-cli/)
- **Source:** This repo (`cli/` is the package source)
