#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun entry (program/v1).

Writes exactly one original one-line office joke to entry.txt.
Pure Python standard library, no network, no reads outside the repo,
fully deterministic: every run produces byte-identical output.
"""

import os
from pathlib import Path

JOKE = (
    "My manager calls it 'wearing many hats' \u2014 I call it four jobs, "
    "one paycheck, and a hat that fits none of them."
)


def resolve_output_dir() -> Path:
    """Honour $MAKEFUN_OUTPUT_DIR, fall back to /output, then ./out."""
    if env_dir := os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./out")


def main() -> None:
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 chars"
    assert "\n" not in JOKE, "joke must be a single line"
    assert JOKE.strip() == JOKE, "joke must not be only whitespace"
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
