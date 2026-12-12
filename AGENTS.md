# AGENTS.md — todo-cli

## Project Overview
Python CLI todo application with JSON storage. Entry point: `todo` command (installed via `pip install -e .`).

## Commands
- `todo add "title"` — Add task (title: non-empty, no leading/trailing spaces, no digits)
- `todo list` — List all tasks
- `todo done <id>` — Toggle task completion
- `todo delete <id>` — Delete task

## Data Storage
- Default: `data/tasks.json` (created automatically)
- Override: `TODO_FILE` environment variable or `--file` flag

## Development
```bash
# Install in dev mode
pip install -e .

# Run tests
pytest

# Run single test file
pytest tests/test_service.py
```

## Architecture
```
src/todo_cli/
├── cli/main.py          # CLI entry point, argparse
├── service/todo.py      # Business logic (add, list, mark_done, delete)
└── storage/json_store.py # JSON load/save
```

## Validation Rules (service/todo.py:_validate_title)
- Title cannot be empty or whitespace-only
- Title cannot have leading/trailing spaces
- Title cannot contain digits

## Testing Patterns
- Tests use `tempfile.TemporaryDirectory` + `pathlib.Path`
- Service tests: `tests/test_service.py`
- Storage tests: `tests/test_storage.py`
- CLI tests: `tests/test_cli.py` (uses helper `run_cli` capturing stdout/stderr/env)

## CI/Config
- pytest configured in `pyproject.toml` with `testpaths = ["tests"]`, `pythonpath = ["src"]`
- Kilo config: `.kilo/kilo.jsonc` allows `pytest *` in bash