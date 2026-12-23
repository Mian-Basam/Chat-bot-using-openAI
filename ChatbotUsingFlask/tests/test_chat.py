import pytest

from website import create_app, routes
from website.models import Message


@pytest.fixture
def app(tmp_path):
    return create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": f"sqlite:///{tmp_path / 'test.db'}"})


@pytest.fixture
def calls(monkeypatch):
    seen = []

    def fake_ask(question, previous):
        seen.append((question, [m.message for m in previous]))
        return f"answer to {question}"

    monkeypatch.setattr(routes, "ask", fake_ask)
    return seen


def test_messages_are_saved_and_shown(app, calls):
    client = app.test_client()
    page = client.get("/?query=hello", follow_redirects=True)
    assert b"answer to hello" in page.data
    assert b"answer to hello" in client.post("/").data
    with app.app_context():
        assert [m.messagetype for m in Message.query.all()] == ["sent", "received"]


def test_follow_up_includes_context(app, calls):
    client = app.test_client()
    client.get("/?query=first")
    client.get("/?query=second")
    assert calls[1] == ("second", ["first", "answer to first"])


def test_visitors_cannot_see_each_other(app, calls):
    app.test_client().get("/?query=private")
    other = app.test_client()
    assert b"private" not in other.get("/").data
    other.get("/?query=mine")
    assert calls[1] == ("mine", [])


def test_failed_request_is_not_saved(app, monkeypatch):
    monkeypatch.setattr(routes, "ask", lambda question, previous: None)
    assert b"having trouble connecting" in app.test_client().get("/?query=hello").data
    with app.app_context():
        assert Message.query.count() == 0


def test_messages_are_escaped(app, calls):
    page = app.test_client().get("/?query=<script>x</script>", follow_redirects=True)
    assert b"<script>x" not in page.data
