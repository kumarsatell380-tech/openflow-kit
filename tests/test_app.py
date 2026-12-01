from app import app


def test_home():
    r = app.test_client().get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "OpenFlow Kit running"


def test_list_agents():
    r = app.test_client().get("/agents")
    assert "echo" in r.get_json()["agents"]


def test_run_echo():
    r = app.test_client().post("/run", json={"agent": "echo", "task": "hi"})
    assert r.get_json()["result"] == "hi"


def test_unknown_agent():
    r = app.test_client().post("/run", json={"agent": "nope"})
    assert r.status_code == 404


def test_wordcount():
    r = app.test_client().post("/run", json={"agent": "wordcount", "task": "hello big world"})
    data = r.get_json()
    assert data["words"] == 3
    assert data["characters"] == 15


def test_ai_without_key(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    r = app.test_client().post("/run", json={"agent": "ai", "task": "hi"})
    assert "error" in r.get_json()


def test_ai_reply(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test")

    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {"choices": [{"message": {"content": "hello"}}]}

    monkeypatch.setattr("agents.ai_agent.requests.post", lambda *a, **k: FakeResponse())
    r = app.test_client().post("/run", json={"agent": "ai", "task": "hi"})
    assert r.get_json()["result"] == "hello"
