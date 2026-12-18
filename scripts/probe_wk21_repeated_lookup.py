"""Offline test: the model repeatedly requests the same successful lookup."""
import json
from unittest.mock import patch

from src.agents.better_tools import build_w20_agent
from src.agents.graph import GraphAgent
from src.agents.mock_llm import LLMResponse, MockLLM
from src.agents.wk21_graph import Week21Graph

QUESTION = "What is the annual leave entitlement?"
LIMIT = 3


def repeat_lookup(messages, tools):
    return LLMResponse.tool("lookup_policy", question=QUESTION)


def run_case(label, graph_class):
    base = build_w20_agent(MockLLM(router=repeat_lookup), memory_on=False).base
    base.max_iter = LIMIT
    graph = graph_class(base, budget_units=2 * LIMIT + 2)

    with patch(
        "src.agents.brightpath_agent.lookup_policy",
        return_value={
            "answer": "Eligible employees receive 20 days per complete calendar year.",
            "citations": [{"source": "leave_fixture.txt"}],
        },
    ) as lookup:
        result = graph.run(QUESTION)

    row = {
        "graph": label,
        "iterations": result.iterations,
        "lookup_handler_calls": lookup.call_count,
        "stop_reason": result.stop_reason,
        "tool_statuses": [step.status for step in result.steps],
    }
    print(json.dumps(row), flush=True)
    assert lookup.call_count == result.iterations == LIMIT, row
    assert row["tool_statuses"] == ["ok"] * LIMIT, row
    assert result.stop_reason == "max_iter", row


if __name__ == "__main__":
    run_case("Week 20 baseline", GraphAgent)
    run_case("Week 21 guarded", Week21Graph)
    print("PASS: both graphs bounded the repeated lookup at the iteration limit.")
