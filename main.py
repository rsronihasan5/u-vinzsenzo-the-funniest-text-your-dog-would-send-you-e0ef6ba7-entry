#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Text Your Dog Would Send You (u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7). Stdlib only."""
import os
from pathlib import Path

ENTRY = 'i buried your keys for safekeeping. location: classified. negotiations open at one (1) rotisserie chicken. no police. no baths.'
MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS) or "\n" in text:
        raise ValueError(f"entry must be one line of 1-{MAX_CHARS} characters")
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
