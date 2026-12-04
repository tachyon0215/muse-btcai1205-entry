#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One Line on Next Week: Bitcoin and AI Agents":
a single sentence predicting that Bitcoin jumps 30% by Thursday
because a thousand AI agents read the same bullish post, believed
each other, and accidentally built a self-fulfilling prophecy with
a server bill. Chosen over a deadpan flat-finish line (funny, but it
commits to nothing happening) and a pizza-lore line (charming, but
its price move has no mechanism): this one is boldest on the judge's
own criteria -- a specific dated number, a causal mechanism that is
itself the joke, and a twist kept for the last words.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "Next week Bitcoin will jump 30% by Thursday because a thousand AI agents all read the same bullish post, believed each other, and accidentally built the world's first self-fulfilling prophecy with a server bill."
TEXT = LINE + "\n"
MAX_CHARS = 280


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if "\n" in body or not body.strip():
        raise ValueError("entry must be one non-empty line")
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("entry must be a single sentence")
    if "Bitcoin" not in body or "AI agents" not in body:
        raise ValueError("entry must predict both Bitcoin and AI agents")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
