# OpenFlow Kit

Android-friendly AI agent automation system. Small Flask backend, simple web page, and pluggable agents.

## Features

- Flask backend with `/agents` and `/run` API
- Plug-in agents (`backend/agents/`)
- Simple mobile-friendly web page (`frontend/`)
- Tests with pytest and GitHub Actions CI

## Agents

| Agent | What it does |
|-------|--------------|
| `echo` | Returns the text you send |
| `wordcount` | Counts words and characters |

## Run

```bash
pip install -r requirements.txt
python backend/app.py
```

Open the page on port 5000.

## API

- `GET /agents` lists agents
- `POST /run` with `{"agent": "echo", "task": "hello"}`

## Add a new agent

1. Create `backend/agents/my_agent.py` extending `BaseAgent`
2. Register it in `backend/agents/__init__.py`
3. Add a test in `tests/`

## Test

```bash
python -m pytest
```

## License

MIT
