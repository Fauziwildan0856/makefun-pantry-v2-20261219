"""Write the Midnight Peanut-Soy Emulsion Noodles recipe card entry."""

import os
import sys
from pathlib import Path

CARD = """Midnight Peanut-Soy Emulsion Noodles — 1 serving, 10 min

Ingredients
100 g spaghetti or instant noodles (discard seasoning)
25 g peanut butter (2 tbsp)
15 ml soy sauce (1 tbsp)
5 ml vinegar (1 tsp)
5 g sugar (2 g if peanut butter is sweetened)
5 ml chili oil, optional
50 g frozen peas
60 ml hot noodle water, divided

Method
1. Boil noodles in 1 L water + 5 g salt until just tender (instant 3 min; spaghetti 8-10 min). Add peas for last 1 min. Reserve 60 ml water; drain.
2. In serving bowl, whisk peanut butter with 15 ml hot noodle water to a smooth paste.
3. Whisk in soy, vinegar, sugar, chili oil. Add remaining 45 ml in 3 splashes, whisking, until silky.
4. Toss in hot noodles and peas for 30 seconds until glossy. Eat at once; sauce thickens as it cools.

Pro tip: First splash first: all 60 ml at once makes lumps; gradual water builds an emulsion that clings instead of pooling.
"""


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(CARD, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != CARD:
        print(
            "FAIL: entry.txt read back does not match CARD exactly "
            f"(read {len(written)} chars, expected {len(CARD)})",
            file=sys.stderr,
        )
        return 1
    if not written.endswith("\n") or written.endswith("\n\n"):
        print("FAIL: entry.txt must end with exactly one newline", file=sys.stderr)
        return 1
    if not 600 <= len(written) <= 950:
        print(f"FAIL: length {len(written)} outside 600-950", file=sys.stderr)
        return 1
    if len(written) > 1000:
        print(f"FAIL: length {len(written)} exceeds hard cap 1000", file=sys.stderr)
        return 1

    print(f"OK {len(written)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
