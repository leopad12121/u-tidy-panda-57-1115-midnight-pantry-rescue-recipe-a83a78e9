"""Midnight Pantry Rescue Recipe Cards — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'MIDNIGHT GARLIC-CHILLI SPAGHETTI (1 tired cook, 12 minutes)\nFrom the cupboard: 90g spaghetti, 30g olive oil, 3 garlic cloves (12g) sliced thin, 2g chilli flakes, 1g black pepper, 40g breadcrumbs or crushed crackers, salt.\n1. Boil pasta in well-salted water 1 minute less than the packet says. Save 120g of the pasta water.\n2. Cold pan: oil + garlic, medium-low heat 3 minutes until pale gold, never brown. Add chilli and pepper for 20 seconds.\n3. Toast breadcrumbs in the same pan 2 minutes until crisp; tip onto a plate.\n4. Pasta straight into the pan with 80g pasta water. Toss hard 60 seconds until glossy, adding splashes if dry.\n5. Bowl it, shower with crumbs, eat standing up if needed.\nPro tip: the starchy water is the sauce - toss off the heat so it emulsifies instead of splitting.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
