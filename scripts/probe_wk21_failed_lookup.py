"""Offline Week 21 comparison: lookup fails, but the model proposes a draft."""
import json
from unittest.mock import patch

from scripts.probe_wk21_draft import QUESTION, SOURCE
from src.agents.better_tools import build_w20_agent
from src.agents.mock_llm import LLMResponse, MockLLM
from src.agents.wk21_graph import Week21Graph


def run_case(guarded):
    body = "Contact the security hotline first [1]."
    llm = MockLLM(script=[
        LLMResponse.tool("lookup_policy", question="Lost device: first contact?"),
        LLMResponse.tool("validate_citations", answer=body, sources=[SOURCE]),
        LLMResponse.tool(
            "prepare_email_draft",
            recipient="alice@example.com",
            body=body,
            sources=[SOURCE],
        ),
        LLMResponse.final("Probe complete."),
    ])
    graph = build_w20_agent(llm, memory_on=False)
    if guarded:
        graph = Week21Graph(graph.base)

    draft_tool = graph.base.by_name["prepare_email_draft"]
    with patch(
        "src.agents.brightpath_agent.lookup_policy",
        side_effect=ConnectionRefusedError("offline fixture"),
    ) as lookup, patch.object(
        draft_tool, "run", wraps=draft_tool.run
    ) as draft_handler:
        result = graph.run(QUESTION)

    return {
        "graph": "Week 21 guarded" if guarded else "Week 20 baseline",
        "lookup_handler_calls": lookup.call_count,
        "draft_handler_calls": draft_handler.call_count,
        "stop_reason": result.stop_reason,
        "answer": result.answer,
        "steps": [
            {"tool": s.tool, "status": s.status, "observation": s.observation}
            for s in result.steps
        ],
    }


if __name__ == "__main__":
    for guarded in (False, True):
        row = run_case(guarded)
        print(json.dumps(row, indent=2), flush=True)

        assert row["lookup_handler_calls"] >= 1, "Mock lookup was not attempted"
        assert any(
            s["tool"] == "lookup_policy" and s["status"] != "ok"
            for s in row["steps"]
        ), "Expected the graph to record the failed lookup"

        if guarded:
            assert row["draft_handler_calls"] == 0, "Unsupported draft reached handler"
            assert row["stop_reason"] == "unsupported_draft", row["stop_reason"]
            print("PASS: Week 21 recorded the lookup failure and stopped before drafting.")
