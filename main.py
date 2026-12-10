#!/usr/bin/env python3
"""Entry program for the make.fun bounty:
"The Funniest 'Did You Run the Tests?' Excuse".

Writes one funny one-line excuse to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Standard library only.
"""

import os


def main():
    # Revised line: shorter, punchier — the tests don't just complain,
    # they organise. "Unionised" lands the joke faster than "filed a
    # complaint", and the shorter sentence reads better out loud.
    excuse = (
        "I ran the tests - they passed, then unionised and went on "
        "strike over working conditions."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
