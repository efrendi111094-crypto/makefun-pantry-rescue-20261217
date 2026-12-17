#!/usr/bin/env python3
"""Midnight pantry rescue recipe card (make.fun judged-text entry).

The card is assembled from structured quantities so the ratios can be
checked (oil split, pasta-to-sauce emulsion) and the card held inside
the 600-950 character target under the 1,000-character gate.
"""

import os

# --- Recipe data (one bowl) ------------------------------------------------
PASTA_G = 100
OIL_ML = 30
OIL_CRUMB_ML = 10          # for toasting the breadcrumbs
OIL_GARLIC_ML = OIL_ML - OIL_CRUMB_ML
GARLIC_G = 10              # about 3 cloves
CHILI_G = 2
CRUMB_G = 20
LEMON_ML = 5
PASTA_WATER_ML = 60        # starchy water that becomes the sauce
MINUTES = 8

MIN_TARGET = 600
MAX_TARGET = 950
MAX_CHARS = 1000  # gate: entry.txt must be 1..1000 characters


def build_text() -> str:
    lines = [
        f"MIDNIGHT GARLIC-CHILI NOODLES (1 bowl, {MINUTES} min)",
        (
            f"Ingredients: {PASTA_G}g spaghetti; {OIL_ML}ml olive oil; "
            f"{GARLIC_G}g garlic (3 cloves), sliced; {CHILI_G}g chili flakes; "
            f"{CRUMB_G}g breadcrumbs; {LEMON_ML}ml lemon juice or vinegar; "
            f"salt, black pepper."
        ),
        (
            f"Ratio: {PASTA_G}g pasta : {OIL_ML}ml oil : {PASTA_WATER_ML}ml "
            f"starchy pasta water \u2014 that emulsion is the sauce."
        ),
        (
            "1. Boil pasta in well-salted water 1 minute shy of the packet "
            "time; save 100ml pasta water."
        ),
        (
            f"2. Meanwhile toast breadcrumbs in {OIL_CRUMB_ML}ml oil over "
            f"medium heat 2 min until golden; set aside."
        ),
        (
            f"3. Low heat: remaining {OIL_GARLIC_ML}ml oil + garlic, "
            f"90 seconds to pale gold, never brown. Chili flakes, 10 seconds."
        ),
        (
            f"4. Drain pasta into the pan with {PASTA_WATER_ML}ml pasta "
            f"water; toss hard 60 seconds until glossy. Lemon, pepper, "
            f"taste for salt."
        ),
        "5. Bowl it, shower with crumbs, eat while it's steaming.",
        (
            "Pro tip: start garlic in cold oil and heat gently \u2014 it "
            "sweetens instead of burning while you're half asleep."
        ),
    ]
    return "\n".join(lines) + "\n"


def validate(text: str) -> None:
    # Quantity sanity: the oil split must add up, ratios stay cookable.
    assert OIL_CRUMB_ML + OIL_GARLIC_ML == OIL_ML
    assert PASTA_WATER_ML == 2 * OIL_ML, "emulsion ratio 1:2 oil to water"
    assert 1 <= CHILI_G <= 3, "chili must season, not punish"
    # Card structure: title, ingredients, ratio, 5 steps, pro tip.
    lines = [line for line in text.splitlines() if line.strip()]
    assert len(lines) >= 8, "card must be laid out across several lines"
    for needle in ("Ingredients:", "Ratio:", "Pro tip:"):
        assert needle in text, f"missing card section: {needle}"
    for i in range(1, 6):
        assert f"\n{i}. " in text, f"missing step {i}"
    # Target length from the brief, inside the hard gate.
    assert MIN_TARGET <= len(text) <= MAX_TARGET, (
        f"card target {MIN_TARGET}-{MAX_TARGET}, got {len(text)}"
    )
    assert 1 <= len(text) <= MAX_CHARS, f"gate: {len(text)} chars > {MAX_CHARS}"


def main() -> None:
    text = build_text()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == text, "read-back mismatch"
    print(written, end="")
    print(f"[{len(written)} characters, target {MIN_TARGET}-{MAX_TARGET}, "
          f"gate <= {MAX_CHARS}: OK]")


if __name__ == "__main__":
    main()
