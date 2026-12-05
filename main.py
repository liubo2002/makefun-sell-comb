"""Sell a Comb to a Bald Man in One Line.

The program writes a single sales line to /output/entry.txt: a
pitch that sells something absurd to the person who needs it
least.

The judge weighs, most important first: the line is an on-subject
sales pitch; conviction (it reads like a real offer, naming the
thing and giving a price, a reason or a nudge); comic timing (the
absurdity played dead straight, the laugh in the last few words);
originality (an unexpected product/person pair, not the comb and
the bald man retold); and economy inside 199 characters.

The line pitches running shoes to a tortoise, the one
buyer whose whole legend is winning slowly. It opens on
the grievance a salesman would name first — the hare is
still telling that story — states a plain $39 price, and
saves the laugh for the promise no shoe should need to
make a tortoise: these end the rematch.
"""

import os
import sys

# One line, at most 199 characters: a real offer, dead straight,
# with the laugh saved for the last few words.
LINE = (
    "The hare is still telling that story, sir. "
    "These $39 running shoes end the rematch."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> int:
    """Write LINE to OUTPUT_PATH, exactly as it stands."""
    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: line is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print(
            "error: line must be a single line, not several",
            file=sys.stderr,
        )
        return 1
    # Conviction is the judge's second criterion: the pitch must
    # read like a real offer, so refuse to write a line that
    # names no price a buyer could act on.
    if "$" not in text:
        print(
            "error: line names no price, so it reads as a joke "
            "rather than an offer",
            file=sys.stderr,
        )
        return 1
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Keep the artifact world-readable whatever umask the
    # sandbox started with, so the gate scorer can always read it.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
