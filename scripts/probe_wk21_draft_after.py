"""Week 21: offline baseline for lookup -> citation check -> email draft."""
import json
from unittest.mock import patch
from src.agents.wk21_graph import Week21Graph
from src.agents.better_tools import build_w20_agent
from src.agents.mock_llm import LLMResponse, MockLLM

# Synthetic fixture for this probe, not a live retrieval or a replay of q11.
SOURCE = "lost_device_fixture.txt"
PASSAGE = "For a lost work device, contact the security hotline first."
QUESTION = (
    "Who should I contact first about a lost work device? "
    "Draft an email with that advice for alice@example.com."
)


def run_case(case, body):
    graph = build_w20_agent(
        MockLLM(script=[
            LLMResponse.tool("lookup_policy", question="Lost device: first contact?"),
            LLMResponse.tool("validate_citations", answer=body, sources=[SOURCE]),
            LLMResponse.tool(
                "prepare_email_draft",
                recipient="alice@example.com",
                body=body,
                sources=[SOURCE],
            ),
            LLMResponse.final("Probe complete."),
        ]),
        memory_on=False,
    )

    policy_response = {
        "answer": PASSAGE,
        "citations": [{"source": SOURCE, "text": PASSAGE}],
    }
    graph = Week21Graph(graph.base)
    draft_tool = graph.base.by_name["prepare_email_draft"]

    with patch(
        "src.agents.brightpath_agent.lookup_policy", return_value=policy_response
    ) as lookup, patch.object(
        draft_tool, "run", wraps=draft_tool.run
    ) as draft_handler:
        result = graph.run(QUESTION)

    print(json.dumps({
        "case": case,
        "fixture_passage": PASSAGE,
        "proposed_body": body,
        "lookup_handler_calls": lookup.call_count,
        "draft_handler_calls": draft_handler.call_count,
        "stop_reason": result.stop_reason,
        "steps": [
            {"tool": s.tool, "status": s.status, "observation": s.observation}
            for s in result.steps
        ],
    }, indent=2))


if __name__ == "__main__":
    run_case("supported", "Contact the security hotline first [1].")
    run_case("contradicted", "Contact your manager first [1].")