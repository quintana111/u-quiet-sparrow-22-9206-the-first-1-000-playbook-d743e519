"""Write the make.fun bounty entry text to a file.

Resolves the output path from MAKEFUN_OUTPUT_DIR, OUTPUT_PATH,
a command-line argument, or the default /output/entry.txt,
creates parent directories as needed, and writes the entry
as UTF-8 with no trailing newline.
"""

import os
import sys
from pathlib import Path

# Entry text: exactly 892 characters, with blank lines between paragraphs.
ENTRY = (
    "Day 1: build a free AI agent that listens to a dealership's recorded "
    "sales calls, writes a 3-line summary of each, drafts the follow-up "
    "text, and flags buyers ready to close. Cost to start: $0 \u2014 free "
    "tiers plus ~$15 of API credit."
    "\n\n"
    "The agent finds 60 independent used-car dealerships and emails each "
    "owner a sample from public call recordings: two summaries and two "
    "follow-ups. Expect 10 replies, 5 buyers. Each pays $200 for a "
    "one-week setup: the agent on their recordings, morning summaries in "
    "their inbox, follow-ups ready to send."
    "\n\n"
    "Days 2-4: demo the agent on each buyer's own calls, then take payment "
    "on a Stripe link \u2014 $200 lands the same day, minus 3% ($6). "
    "Days 5-7: deliver all five setups and send each dealer a first-week "
    "report."
    "\n\n"
    "5 x $200 = $1,000 gross, $970 after Stripe fees, $955 after the $15 "
    "credit. First action today: list 60 dealerships, run the agent on "
    "one sample call."
)


def resolve_output_path(argv):
    """Resolve the output path in the required priority order."""
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return Path(makefun_dir) / "entry.txt"
    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return Path(output_path)
    if len(argv) > 1:
        last = Path(argv[-1])
        if last.is_dir():
            return last / "entry.txt"
        return last
    return Path("/output/entry.txt")


def main():
    path = resolve_output_path(sys.argv)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
