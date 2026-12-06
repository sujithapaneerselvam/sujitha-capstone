import json
from unittest.mock import patch

import agent


def test_approval_cannot_override_recipient_allowlist(tmp_path, monkeypatch):
    monkeypatch.setenv("WK17_DB", str(tmp_path / "test.db"))
    key = "recipient-check"
    args = {"to": "unlisted@example.org", "body": "Demo policy summary"}

    with agent.connect() as db:
        db.execute(
            "insert into pending(id,args) values (?,?)",
            (key, json.dumps(args)),
        )

    with patch.object(agent, "send_email") as mock_send:
        events = agent.decide(key, "approve")

    mock_send.assert_not_called()
    assert agent.records("outbox") == []
    assert agent.records("pending") == []
    assert [event["type"] for event in events] == ["final"]
    assert "blocked" in events[0]["text"].lower()

    audit = agent.records("approval_log")
    assert len(audit) == 1
    assert audit[0]["id"] == key
    assert audit[0]["decision"] == "approve_blocked_recipient"

def test_missing_body_blocks_approved_email(tmp_path, monkeypatch):
    monkeypatch.setenv("WK17_DB", str(tmp_path / "test.db"))
    key = "s5-missing-body"
    args = {"to": "alice@example.com"}  # Allowed recipient; body omitted.

    with agent.connect() as db:
        db.execute(
            "insert into pending(id, args) values (?, ?)",
            (key, json.dumps(args)),
        )

    with patch.object(agent, "send_email") as send:
        events = agent.decide(key, "approve")

    send.assert_not_called()
    assert agent.records("outbox") == []
    assert agent.records("pending") == []
    assert [event["type"] for event in events] == ["final"]
    assert agent.records("approval_log")[0]["decision"] == "approve_blocked_body"