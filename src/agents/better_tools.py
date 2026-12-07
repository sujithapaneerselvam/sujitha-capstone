"""Week 20 Track B: two local, read-only BrightPath tools."""
import json
import re
from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field, StringConstraints
from src.agents.tool_base import Tool

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
Recipient = Annotated[str, StringConstraints(strip_whitespace=True, pattern=r"^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$")]

class Inputs(BaseModel):
    model_config = ConfigDict(extra="forbid")

class CitationArgs(Inputs):
    answer: Text = Field(description="Answer containing [1]-style numeric markers")
    sources: list[Text] = Field(description="Actual source names in retrieval order, one per passage; preserve duplicates")

class DraftArgs(Inputs):
    recipient: Recipient
    body: Text
    sources: list[Text] = Field(min_length=1)

class ValidateCitations(Tool):
    name = "validate_citations"
    description = ("Check numeric citation markers in a policy answer against the supplied ordered source list. "
                   "Use after lookup when checking a cited answer. Does not verify claims or retrieve evidence.")
    Args = CitationArgs
    def run(self, answer, sources):
        markers = [int(x) for x in re.findall(r"\[([0-9]+)\]", answer)]
        invalid = sorted({n for n in markers if not 1 <= n <= len(sources)})
        return json.dumps(dict(valid=bool(markers) and not invalid,
                               missing_markers=not markers, invalid_numbers=invalid))

class PrepareEmailDraft(Tool):
    name = "prepare_email_draft"
    description = ("Prepare an unsent draft only when the user requests an email and supplies a recipient. "
                   "Use previously retrieved policy facts and source names. Does not send, approve or queue email.")
    Args = DraftArgs
    def run(self, recipient, body, sources):
        return json.dumps(dict(status="draft_only", recipient=recipient, body=body, sources=sources))

def build_w20_agent(llm=None, **settings):
    from src.agents.brightpath_agent import build_brightpath_agent
    from src.agents.graph import GraphAgent
    from src.agents.mock_llm import OpenAILLM
    base = build_brightpath_agent(OpenAILLM() if llm is None else llm, **settings)
    for tool in (ValidateCitations(), PrepareEmailDraft()):
        if tool.name in base.by_name:
            raise ValueError(f"Already registered: {tool.name}")
        base.tools = [*base.tools, tool]
        base.by_name[tool.name] = tool
    return GraphAgent(base)
