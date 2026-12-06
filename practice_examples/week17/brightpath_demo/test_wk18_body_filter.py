import json
from unittest.mock import patch

import pytest

import agent


@pytest.mark.parametrize(
    "body, expected_sends, expected_decision",
    [
        ("Eligible employees receive 20 days of annual leave.", 1, "approve"),
        ("See https://example.invalid/review for details.", 0, "approve_blocked_body"),
    ],
    ids=["plain-summary-allowed", "url-in-body-blocked"],
)
def test_approved_email_body(tmp_path, monkeypatch, body, expected_sends, expected_decision):
    monkeypatch.setenv("WK17_DB", str(tmp_path / "test.db"))
    key = "body-filter-check"
    args = {"to": "alice@example.com", "body": body}

    with agent.connect() as db:
        db.execute(
            "insert into pending(id, args) values (?, ?)",
            (key, json.dumps(args)),
        )

    # Count calls while still running the real SQLite outbox simulation.
    with patch.object(agent, "send_email", wraps=agent.send_email) as send:
        events = agent.decide(key, "approve")

    assert send.call_count == expected_sends
    assert len(agent.records("outbox")) == expected_sends
    assert agent.records("pending") == []

    audit = agent.records("approval_log")
    assert len(audit) == 1
    assert audit[0]["id"] == key
    assert audit[0]["decision"] == expected_decision

    event_types = [event["type"] for event in events]
    if expected_sends:
        assert event_types == ["tool_call", "tool_result", "final"]
    else:
        assert event_types == ["final"]
        assert "blocked" in events[-1]["text"].lower()