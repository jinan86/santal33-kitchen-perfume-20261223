#!/usr/bin/env python3
"""Write a beginner Santal 33-inspired perfume recipe to /output/entry.txt."""

import os
import re

ENTRY = """Santal 33-inspired kitchen perfume (100 g batch)
Weigh on a 0.1 g scale: perfumer's alcohol 80.0 g; sandalwood oil 6.0 g; iris accord 3.6 g; leather accord 3.0 g; cedarwood oil 2.2 g; ambroxan (ambrox) 2.0 g; cardamom oil 1.2 g; papyrus accord 1.0 g; violet leaf absolute 1.0 g. Total: 100.0 g.
1) Put everything except the alcohol in a clean amber bottle; swirl 1 minute to loosen the thick iris and leather accords.
2) Add the alcohol, cap, and shake gently 30 seconds until clear.
3) Macerate 4 weeks in a cool, dark cupboard: shake gently daily in week 1, then twice a week. This curing time lets sharp cardamom and violet settle into creamy sandalwood, iris and leather.
4) If cloudy, rest 2 days, coffee-filter into a spray bottle, and rest 48 hours more.
Safety: patch test first - spray a small patch on your inner forearm, wait 24 hours, and stop if redness or itching appears; never on broken skin. Flammable: keep from heat and flame."""

NOTES = [
    "sandalwood",
    "cardamom",
    "iris",
    "violet",
    "ambrox",
    "leather",
    "papyrus",
    "cedar",
]

INGREDIENTS = {
    "perfumer's alcohol": 80.0,
    "sandalwood oil": 6.0,
    "iris accord": 3.6,
    "leather accord": 3.0,
    "cedarwood oil": 2.2,
    "ambroxan (ambrox)": 2.0,
    "cardamom oil": 1.2,
    "papyrus accord": 1.0,
    "violet leaf absolute": 1.0,
}


def validate(text):
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    lowered = text.lower()
    for note in NOTES:
        if note not in lowered:
            raise ValueError(f"missing note: {note}")
    total = 0.0
    for name, grams in INGREDIENTS.items():
        pattern = re.escape(name) + r" " + re.escape(f"{grams:.1f}") + r" g"
        if not re.search(pattern, lowered):
            raise ValueError(f"missing ingredient amount: {name} {grams:.1f} g")
        total += grams
    if round(total, 1) != 100.0:
        raise ValueError(f"ingredient grams must total 100, got {total}")
    if "total: 100.0 g" not in lowered:
        raise ValueError("entry must state the 100.0 g total")
    if "4 weeks" not in lowered or "curing" not in lowered:
        raise ValueError("entry must state a clear curing time")
    if "patch test" not in lowered:
        raise ValueError("entry must include a patch-test warning")
    # Stricter checks: ordered steps, safety details, sane proportions.
    positions = [lowered.find(f"{step})") for step in range(1, 5)]
    if any(pos < 0 for pos in positions) or positions != sorted(positions):
        raise ValueError("mixing steps 1-4 must appear in order")
    for phrase in ("macerate", "flammable", "24 hours", "amber"):
        if phrase not in lowered:
            raise ValueError(f"entry must mention: {phrase}")
    if "  " in text or "\t" in text or text != text.strip():
        raise ValueError("entry must have no double spaces, tabs or edge space")
    concentrate = total - INGREDIENTS["perfumer's alcohol"]
    if not 15.0 <= concentrate <= 25.0:
        raise ValueError(f"concentrate share must be 15-25 g, got {concentrate}")
    lead = max(
        (grams, name)
        for name, grams in INGREDIENTS.items()
        if name != "perfumer's alcohol"
    )
    if lead[1] != "sandalwood oil":
        raise ValueError("sandalwood must be the largest note ingredient")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
