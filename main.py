"""Save the Burnt Rice: A Three-Step Kitchen Rescue -- make.fun entry.

Writes exactly three short steps to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The gate accepts UTF-8 text of
1 to 280 characters that is not only whitespace.

Research angle: the judge brief rewards a rescue a home cook can do
right now with a pot, lid, spoon, bowl, towel or stove already at hand
-- no gadget, no shopping trip -- that keeps the saved rice fluffy and
separate, cuts the burnt smell, and keeps charred bits out. The folk
bread/onion trick needs an ingredient the brief never lists, so this
entry uses only the listed tools: a cold wet towel under the pot to
stop the scorch rising, a 2 cm sacrifice layer left above the crust so
no char rides along, then the rice spread shallow under a dry towel so
smoke vents and steam is caught instead of raining back and turning
the grains mushy. No water is added, on purpose.
"""

import os
import sys

STEPS = (
    "1. Off heat\u2014don't stir or scrape. Sit pot 1 min on cold wet "
    "towel; scorch stops rising.",
    "2. Spoon pale rice into wide bowl, stopping 2 cm above "
    "crust\u2014leave it behind.",
    "3. Spread shallow, dry towel on top 5 min to vent smoke/catch "
    "steam; fluff gently\u2014no water, grains stay separate.",
)

ENTRY = "\n".join(STEPS)

MIN_CHARS = 1
MAX_CHARS = 280
EXPECTED_STEPS = 3


def validate(text):
    """Raise ValueError unless text satisfies the bounty gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate is %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\r" in text or "\t" in text:
        raise ValueError("entry must use plain lines, no CR or tabs")
    lines = text.split("\n")
    if any(not line.strip() for line in lines):
        raise ValueError("entry steps must not be blank")
    if len(lines) != EXPECTED_STEPS:
        raise ValueError(
            "entry has %d lines, need exactly %d steps"
            % (len(lines), EXPECTED_STEPS)
        )
    for number, line in enumerate(lines, start=1):
        if not line.startswith("%d. " % number):
            raise ValueError("step %d is not numbered in order" % number)
        if not line.rstrip().endswith("."):
            raise ValueError("step %d does not end as a sentence" % number)
    text.encode("utf-8")  # gate requires UTF-8 text


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
