"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes the single excuse line to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output, the harness default).
"""

import os

LINE = (
    "It works on my machine \u2014 by which I mean an uncommitted .env, "
    "a global package I don't remember installing, and a cache nobody "
    "has dared clear since the incident. The README isn't lazy; "
    "it's the confession."
)

assert 1 <= len(LINE) <= 280


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
