import json
import pytest
from pydantic import ValidationError
from src.agents.better_tools import ValidateCitations, PrepareEmailDraft, build_w20_agent

@pytest.mark.parametrize("answer,valid,bad", [
    ("20 days [1].", True, []), ("20 days.", False, []),
    ("20 days [2].", False, [2]), ("20 days [0].", False, [0])])
def test_markers(answer, valid, bad):
    result = json.loads(ValidateCitations().call(dict(answer=answer, sources=["leave.txt"])))
    assert result["valid"] is valid and result["invalid_numbers"] == bad

def test_draft():
    args = dict(recipient="alice@example.com",body="20 days [1].",sources=["leave.txt"])
    assert json.loads(PrepareEmailDraft().call(args)) == dict(status="draft_only", **args)

@pytest.mark.parametrize("change",[{"body":" "},{"recipient":"not-an-address"},{"sources":[]}])
def test_invalid_draft(change):
    with pytest.raises(ValidationError):
        PrepareEmailDraft().call(dict(dict(recipient="alice@example.com",body="Summary",sources=["leave.txt"]), **change))

def test_graph_dispatch():
    from src.agents.mock_llm import MockLLM, LLMResponse
    graph = build_w20_agent(MockLLM(script=[
        LLMResponse.tool("validate_citations", answer="20 days [2].", sources=["leave.txt"]),
        LLMResponse.final("Citation [2] is out of range.")
    ]), memory_on=False)
    result = graph.run("Check the citation numbers.")
    assert len(result.steps) == 1 and result.steps[0].status == "ok"
    assert json.loads(result.steps[0].observation)["invalid_numbers"] == [2]
