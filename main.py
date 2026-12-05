#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence and under
200 characters, to /output/entry.txt.
"""

import os

JOKE = (
    "The fire drill is the only meeting everyone attends, "
    "because it's the only one with an exit plan."
)


def main() -> None:
    joke = JOKE.strip()
    # Gate: 1-199 characters, not only whitespace.
    if not (1 <= len(joke) <= 199):
        raise SystemExit(f"joke is {len(joke)} characters, must be 1-199")
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation inside.
    if joke.count(".") != 1 or not joke.endswith("."):
        raise SystemExit("joke must be exactly one sentence")
    if any(c in joke for c in "?!;"):
        raise SystemExit("joke must be exactly one sentence")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke)
    # The grader reads outputs as another user: make the file
    # readable by everyone (mode 0644) before exiting.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
