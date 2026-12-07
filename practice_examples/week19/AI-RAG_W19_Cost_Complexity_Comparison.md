# W19 · Cost + Complexity Comparison · <Your Capstone>
*Lab Step 3 → commit as `docs/wk19-comparison.md`. Honest numbers. (Notebook 1 shows the method.)*

Use your **W18 cost-per-call** ($______ / call) for both estimates.

## Expected LLM calls per query
| | Multi-agent | Single-agent + tools |
|---|---|---|
| Supervisor / planning calls | | — |
| Worker / tool calls | | |
| Hand-off / synthesis calls | | — |
| **Total calls per query** | | |
| **Cost per query** (calls × $/call) | | |
| **Multiplier** (multi ÷ single) | ___× | 1× |

## Complexity estimate (rough)
| Dimension | Multi-agent | Single-agent + tools |
|---|---|---|
| Number of agents | | 1 |
| Message paths (places to break) | | 0 |
| Debug surface | | |
| New failure modes | coordination errors, role drift, message loss | (none new) |

## Latency note
<multi-agent adds agent-to-agent round-trips → similar or worse latency>

## Verdict (one line)
> On my capstone, multi-agent costs ~___× and adds ___ agents / ___ message paths of
> complexity, for <what it buys / doesn't buy>.
