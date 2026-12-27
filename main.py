#!/usr/bin/env python3
"""Write the one-line recipe for a perfect bowl of ramen."""

import os
from pathlib import Path

ENTRY = (
    "Simmer chicken stock with ginger/garlic 15 min; whisk in 1 tbsp miso, "
    "1 tsp tahini, soy, chili crisp; add ramen 2½ min; top with a 6½-min "
    "egg, scallions, nori, black-garlic oil—smoky silk per slurp."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"Entry must be 1-200 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")
    if ENTRY != ENTRY.strip() or "  " in ENTRY:
        raise ValueError("Entry must not have padding or double spaces")
    if not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        raise ValueError("Entry must be exactly one sentence")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
