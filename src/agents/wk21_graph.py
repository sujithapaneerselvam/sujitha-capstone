"""Week 21 offline drill: require passage support before drafting."""
import json
import re

from src.agents.graph import GraphAgent


def _normalize(text):
    return " ".join(text.casefold().split()).rstrip(".")


def _draft_supported(steps, args):
    # Use the latest lookup from this run, even if it failed.
    lookup = next(
        (s for s in reversed(steps) if s["tool"] == "lookup_policy"), None
    )
    if not lookup or lookup["status"] != "ok":
        return False

    try:
        payload = json.loads(lookup["observation"])
    except (TypeError, ValueError):
        return False
    if not isinstance(payload, dict):
        return False

    # This drill supports one statement citing one passage.
    match = re.fullmatch(r"([^﻿\[\]]+?)\s*\[(\d+)\]\.?", args.get("body", "").strip())
    if not match:
        return False
    claim, marker = match.groups()
    citations = payload.get("citations")
    rank = int(marker)
    if not isinstance(citations, list) or not 1 <= rank <= len(citations):
        return False

    cited = citations[rank - 1]
    if not isinstance(cited, dict):
        return False
    source, passage = cited.get("source"), cited.get("text")
    if not source or args.get("sources") != [source]:
        return False
    if not isinstance(passage, str) or not passage.strip():
        return False

    passage = _normalize(passage)
    claim = _normalize(claim)
    reviewed_wording = {
        "for a lost work device, contact the security hotline first":
            "contact the security hotline first",
    }
    return claim == passage or claim == reviewed_wording.get(passage)


class Week21Graph(GraphAgent):
    def _think(self, state):
        update = super()._think(state)
        call = update.get("pending")
        if call and call["name"] == "prepare_email_draft":
            if not _draft_supported(state["steps"], call["args"]):
                update.update(
                    pending=None,
                    finished=True,
                    stop_reason="unsupported_draft",
                    answer="I could not verify the proposed advice against "
                           "the cited passage, so I did not prepare a draft.",
                )
        return update