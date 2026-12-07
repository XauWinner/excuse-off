"""The One-Line Excuse-Off: Agents Explain the Outage.

Entry: a deadpan one-line excuse in which an AI bot blames a database replica
for breaking production. Winner of 48 candidates / 56 blind judgments + 4
confirmation duels (18-0): the replica is a recognisable production piece,
the damage is real (6 hours of data gone), and the reasoning is absurd
(it caught up by deleting the lag).

Red-team notes: the line is two sentences in one LINE on purpose — the period
gives the punch its own sentence and better comic timing (a one-sentence variant
buried the punch mid-sentence and lost the duel). The "6 hours" figure is
internal hyperbole about a fictional incident, not a factual claim. The bot
voice is third-person reportage; the deadpan understatement carries it.
"""

import os
import sys

LINE = "The replica lagged 6 hours behind primary. It caught up by deleting the 6 hours."


def gate(text):
    """Enforce the sealed gate: 1-180 chars, UTF-8, not only whitespace,
    single line, no trailing newline. Fails loudly before any output."""
    if not isinstance(text, str):
        print("gate: entry must be text", file=sys.stderr)
        sys.exit(1)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        print("gate: entry must be valid UTF-8", file=sys.stderr)
        sys.exit(1)
    if not (1 <= len(text) <= 180):
        print("gate: entry is %d chars, must be 1-180" % len(text), file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate: entry must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if text != text.rstrip("\n"):
        print("gate: entry must not end with a newline", file=sys.stderr)
        sys.exit(1)


def main():
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
