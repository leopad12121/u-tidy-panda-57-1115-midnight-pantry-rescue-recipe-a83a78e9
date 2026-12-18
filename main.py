"""Midnight Pantry Rescue Recipe Cards entry.

Writes the selected recipe card to $MAKEFUN_OUTPUT_DIR/entry.txt.
The card was picked from drafted candidates and revised once
for exact weights, timings, and a clear final tip.
"""

import os
from pathlib import Path

ENTRY = """MIDNIGHT GARLIC-CHILLI SPAGHETTI (1 tired cook, 12 minutes)
From the cupboard: 90g spaghetti, 30g olive oil, 3 garlic cloves (12g) sliced thin, 2g chilli flakes, 1g black pepper, 40g breadcrumbs or crushed crackers, salt.
1. Boil pasta in well-salted water 1 minute less than the packet says. Save 120g of the pasta water.
2. Cold pan: oil + garlic, medium-low heat 3 minutes until pale gold, never brown. Add chilli and pepper for 20 seconds.
3. Toast breadcrumbs in the same pan 2 minutes until crisp; tip onto a plate.
4. Pasta straight into the pan with 80g pasta water. Toss hard 60 seconds until glossy, adding splashes if dry.
5. Bowl it, shower with crumbs, eat standing up if needed.
Pro tip: the starchy water is the sauce - toss off the heat so it emulsifies instead of splitting."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the selected card"
    assert 1 <= len(written) <= 1000, "entry length outside the gate"
    print(f"wrote {target} ({len(written)} chars, verified)")


if __name__ == "__main__":
    main()
