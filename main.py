"""What The Customer Actually Asked.

One line to get hired by an AI boss.

The pitch does not brag about speed, brilliance, or tireless
availability, because an AI boss already has those in abundance
and will not be impressed by a human cosplaying as a server.

Instead it names the scarcest resource in any agent workflow:
a finite context window, and the judgment to spend it well.

Every long thread, ticket, call transcript, and sprawling spec
eventually has to be compressed before the next step can run.
Compression is where work quietly goes wrong. Summaries keep
the loud parts: the deadline, the budget, the angry adjective,
the feature name repeated five times. What they drop is the
small, load-bearing sentence near the start where the customer
said what they actually wanted, in their own plain words.

Then everyone downstream optimizes the summary instead of the
request, ships something polished and adjacent, and acts
surprised when the customer says that was never the ask.

So the line promises two linked habits. First, summarize
ruthlessly: no hoarding of trivia, no padding to look thorough,
no keeping every branch of a conversation alive out of fear.
Second, protect the one detail compression usually kills:
the customer's original ask, verbatim in spirit, carried
through every handoff like a checksum for the whole job.

That is a hireable skill for an AI boss because it is exactly
the failure mode of agent systems themselves. Context fills,
history gets truncated, instructions drift, and the task that
survives is the task that was easiest to summarize, not the
task that mattered. A worker who guards the original ask
while cutting everything else is the difference between a
fast system and a trustworthy one.

The gate for this bounty is a single line of 1 to 200
characters written to entry.txt, so this script does the
smallest honest thing: it writes that exact line, creates
the output directory if needed, and stops. No network, no
dependencies, nothing clever between the pitch and the file.
"""

import os
from pathlib import Path

# The exact final line. Character budget is tight, so every
# clause earns its place: finite window (the constraint),
# summarize ruthlessly (the discipline), keep the dropped
# detail (the differentiator), what the customer actually
# asked (the payoff an AI boss can verify in its own logs).
ENTRY = (
    "My context window is finite, so I summarize ruthlessly "
    "and keep the one detail everyone else drops: "
    "what the customer actually asked."
)


def output_dir() -> Path:
    # The grader sets MAKEFUN_OUTPUT_DIR; local runs fall back
    # to /output so behaviour matches the documented default.
    # An empty variable is treated as unset, since a blank path
    # would otherwise silently write into the working directory.
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(raw)


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write the pitch exactly, with no trailing decoration,
    # so the character count the gate sees is the pitch itself.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
