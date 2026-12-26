"""M4 experiment: a supervisor delegates BrightPath tools to two workers."""
import json
from typing import TypedDict

from langgraph.graph import END, START, StateGraph
from src.agents.better_tools import build_w20_agent
from src.agents.mock_llm import OpenAILLM
from src.agents.raw_react import SYSTEM
from src.ingest.pipeline import _scrub_text


class State(TypedDict):
    question: str
    messages: list
    steps: list
    pending: dict
    route: str
    answer: str
    stop_reason: str
    turns: int


def build_crew(model="gpt-4o-mini"):
    base = build_w20_agent(llm=OpenAILLM(model=model), memory_on=False).base
    owners = {
        "lookup_policy": "retrieval_worker",
        "validate_citations": "tool_worker",
        "prepare_email_draft": "tool_worker",
    }
    tools = [base.by_name[name] for name in owners]

    def supervisor(state):
        if state["turns"] >= base.max_iter:
            return {
                "route": "done", "stop_reason": "max_iter",
                "answer": "Stopped at the supervisor's iteration limit.",
            }

        response = base.llm.complete(state["messages"], tools)
        turns = state["turns"] + 1
        if response.kind == "final":
            return {
                "turns": turns, "route": "done", "stop_reason": "final",
                "answer": response.content or "",
            }

        name = response.tool_name
        if name not in owners:
            return {
                "turns": turns, "route": "done", "stop_reason": "unknown_tool",
                "answer": "The requested tool is unavailable.",
            }

        return {
            "turns": turns, "route": owners[name],
            "pending": {"name": name, "args": response.tool_args or {}},
        }

    def make_worker(owner):
        def execute(state):
            call = state["pending"]
            name, args = call["name"], call["args"]
            if owners.get(name) != owner:
                raise ValueError(f"{owner} cannot execute {name}")

            # Preserve the baseline's argument validation and tool defenses.
            observation, status = base._execute(name, args)
            call_id = f"m4_{state['turns']}"
            messages = state["messages"] + [
                {
                    "role": "assistant", "content": None,
                    "tool_calls": [{
                        "id": call_id, "type": "function",
                        "function": {"name": name, "arguments": json.dumps(args)},
                    }],
                },
                {"role": "tool", "tool_call_id": call_id, "content": observation},
            ]
            step = {
                "worker": owner, "tool": name, "args": args,
                "status": status, "observation": observation,
            }
            return {
                "messages": messages,
                "steps": state["steps"] + [step],
                "pending": {},
            }
        return execute

    graph = StateGraph(State)
    graph.add_node("supervisor", supervisor)
    for owner in ("retrieval_worker", "tool_worker"):
        graph.add_node(owner, make_worker(owner))
        graph.add_edge(owner, "supervisor")
    graph.add_edge(START, "supervisor")
    graph.add_conditional_edges("supervisor", lambda s: s["route"], {
        "retrieval_worker": "retrieval_worker",
        "tool_worker": "tool_worker",
        "done": END,
    })
    app = graph.compile()

    def run(question):
        clean, _ = _scrub_text(question)
        instruction = (
            "\nYou supervise a retrieval worker and a tool worker. "
            "Use lookup_policy for policy evidence. Use validate_citations "
            "to check numbered references when appropriate. Prepare an unsent "
            "email draft only on explicit request. If evidence is insufficient, "
            "say what could not be verified."
        )
        return app.invoke({
            "question": clean,
            "messages": [
                {"role": "system", "content": SYSTEM + instruction},
                {"role": "user", "content": clean},
            ],
            "steps": [], "pending": {}, "route": "", "answer": "",
            "stop_reason": "", "turns": 0,
        }, config={"recursion_limit": 2 * base.max_iter + 5})

    return run
