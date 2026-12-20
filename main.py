#!/usr/bin/env python3
"""Fridge Grumbles 2AM — one-line entry for make.fun."""
import os
from pathlib import Path

LINE = (
    "It's 2am and dinner still hasn't respawned. It's pickles, "
    "leftovers, and a yogurt from March I'm keeping as evidence."
)
MAX_CHARS = 139


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    assert "\n" not in LINE and LINE == LINE.strip() and LINE, "one clean line only"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
