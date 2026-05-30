# Django Pre-Commit & VS Code Setup

## 1. Install Required Packages

```bash
pip install pre-commit ruff
```

---

## 2. Create `.pre-commit-config.yaml`

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v5.0.0
    hooks:
      - id: check-yaml
      - id: check-merge-conflict
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: mixed-line-ending

  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.11.10
    hooks:
      - id: ruff
```

---

## 3. Create `pyproject.toml`

```toml
[tool.ruff]
line-length = 120
target-version = "py311"

[tool.ruff.lint]
select = [
    "E",
    "W",
    "F",
    "I",
]

ignore = [
    "E501",
]
```

---

## 4. Install Git Hooks

Run once after cloning the repository:

```bash
pre-commit install
```

---

## 5. Validate Existing Code

```bash
pre-commit run --all-files
```

---

## 6. VS Code Extensions

Install:

- Python (Microsoft)
- Ruff (Astral Software)
- Pylance (Microsoft)

---

## 7. VS Code Settings

Open:

```text
Ctrl + Shift + P
```

Search:

```text
Preferences: Open User Settings (JSON)
```

Add:

```json
{
  "editor.formatOnSave": true,

  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff"
  },

  "ruff.nativeServer": "on",
  "python.analysis.typeCheckingMode": "basic"
}
```

---

## 8. Daily Workflow

```text
Write Code
    |
Save File
    |
Ruff Formats Code
    |
git commit
    |
Pre-commit Checks Run
    |
Commit Allowed or Blocked
```

---

## Issues That Will Block Commit

- Unused variables
- Unused imports
- Import order issues
- Merge conflict markers
- Invalid YAML
- Trailing whitespace
- Syntax errors

---

## Useful Commands

Run all checks:

```bash
pre-commit run --all-files
```

Update hook versions:

```bash
pre-commit autoupdate
```

Uninstall hooks:

```bash
pre-commit uninstall
```
