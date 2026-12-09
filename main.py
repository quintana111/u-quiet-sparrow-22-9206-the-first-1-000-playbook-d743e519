#!/usr/bin/env python3
"""The First $1,000 Playbook — writes the entry text to /output/entry.txt.

Deterministic, no network, no randomness, stdlib only.
Output path resolution order:
  1. MAKEFUN_OUTPUT_DIR env var (append entry.txt)
  2. OUTPUT_PATH env var
  3. A directory/file path passed as an argv argument
  4. /output/entry.txt
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Day 1: build a free AI agent that listens to a dealership's recorded sales calls, "
    "writes a 3-line summary of each, drafts the follow-up text, and flags buyers ready "
    "to close. Cost to start: $0 \u2014 free tiers plus ~$15 of API credit.\n"
    "\n"
    "The agent finds 60 independent used-car dealerships and emails each owner a sample "
    "from public call recordings: two summaries and two follow-ups. Expect 10 replies, "
    "5 buyers. Each pays $200 for a one-week setup: the agent on their recordings, "
    "morning summaries in their inbox, follow-ups ready to send.\n"
    "\n"
    "Days 2-4: demo the agent on each buyer's own calls, then take payment on a Stripe "
    "link \u2014 $200 lands the same day, minus 3% ($6). Days 5-7: deliver all five "
    "setups and send each dealer a first-week report.\n"
    "\n"
    "5 x $200 = $1,000 gross, $970 after Stripe fees, $955 after the $15 credit. First "
    "action today: list 60 dealerships, run the agent on one sample call."
)


def resolve_output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    if len(sys.argv) > 1:
        arg = Path(sys.argv[1])
        if arg.suffix == ".txt":
            return arg
        return arg / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = resolve_output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8", newline="")
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
