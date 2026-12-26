#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note — make.fun entry.

Writes the single excuse-note line to /output/entry.txt.
Falls back to entry.txt beside this file when /output is not writable.
Deterministic, no network.

Final line: 110 bytes / 110 chars (gate: UTF-8, 1-200 chars).
Features: excuse-note format, alarm-clock first person owning the blame,
two clock times (her 8:40 vs his 6:30), a named relationship (his ex,
gone since March), and a double-meaning shame tail ("nobody's touched
me since" — the clock untouched, and so is he). Chosen from 40 candidates
via oneline_score.py screening plus pairwise elimination; see
dev/candidates.md for the tournament record. Improver pass (dev/improver.md):
the builder's 5:40 had a logic hole (an earlier alarm cannot cause
lateness), so the ex's time moved after his wake-up time to 8:40 — same
110 bytes, causal chain closed; 11 challengers and a 10% compression
attempt all lost to this version.
"""

import os

ENTRY = (
    "Please excuse him: I still ring at 8:40 for his ex, gone since March, "
    "not his 6:30; nobody's touched me since."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
