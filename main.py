"""Cold brew concentrate recipe: drafts, number check, gate check, pick, write /output/entry.txt.

Judge brief, in order: (1) exact grams of coffee and water, grind cue, steep time,
dilution ratio and one pro secret against bitterness, (2) those numbers exact and in
a sensible concentrate zone, (3) repeatable by a beginner with a scale and a jar,
(4) the secret plausibly cuts bitterness, (5) short, ordered, plain English.
Gate: UTF-8, 1-180 characters, not blank.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CAP = 180
RETAINED_PER_G = 2.0  # grams of water a gram of spent grounds holds back


# Eight drafts, each a different angle on the bitterness secret or steep method.
# (angle, coffee g, water g, steep h, dilution water parts per concentrate part, text)
CANDIDATES = [
    ("fridge steep, no squeeze", 100, 500, 18, 1,
     # Review 66510255: 18h fridge steep, paper filter named, storage rule before the dilution.
     "1) 100g coffee, coarse as sea salt, in 500g cold water (1:5); stir 15s. 2) Cover, fridge 18h. "
     "3) Paper-filter; don't squeeze (adds bitterness). 4) Fridge 7d; mix 1:1 with water."),
    ("sift the fines", 100, 500, 16, 1,
     "100g coffee ground coarse like sea salt; shake in a tea strainer to drop the bitter dust. "
     "Add 500g cold water, fridge 16h, filter. Dilute 1:1. Use within 7 days."),
    ("counter steep 12h", 100, 500, 12, 1,
     "100g coarse coffee (raw sugar size) + 500g room-temp water, stir, cover 12h. Filter, don't press. "
     "Dilute 1:1. Fridge it; drink within 7 days."),
    ("strong 1:4, dilute 1:2", 120, 480, 16, 2,
     "120g coffee, coarse as kosher salt, + 480g cold water. Stir, fridge 16h. Filter without squeezing. "
     "Dilute 1:2 with water. Refrigerate, use in 7 days."),
    ("double paper filter", 100, 500, 16, 1,
     "100g coarse coffee + 500g cold water. Fridge 16h. Pour through a sieve, then a paper filter to catch "
     "bitter silt. Mix 1:1 with water. Keeps 7 days cold."),
    ("stop at 18h max", 90, 450, 15, 1,
     "90g coffee, coarse as breadcrumbs, 450g cold water. Fridge 15h; past 18h turns bitter. Filter, "
     "no squeezing. Dilute 1:1. Fridge, 7 days max."),
    ("wet all grounds", 100, 500, 16, 1,
     "Pour 500g cold water over 100g coarse coffee, stir 15s so no dry clumps. Fridge 16h. Filter gently, "
     "don't squeeze. 1:1 with water. 7 days chilled."),
    ("yield math", 100, 500, 16, 1,
     "100g coarse coffee + 500g cold water, fridge 16h, filter without squeezing: ~300g concentrate. "
     "Add 300g water (1:1) = 4 cups. Keep cold, 7 days."),
]

PICK = 0  # editorial choice: numbered steps, every field, the no-squeeze secret, a safety rule


def numbers_ok(coffee: int, water: int, hours: int, dilution: int) -> bool:
    """Concentrate zone a roaster would accept: brew 1:4-1:8, 12-20h, dilute 1:1-1:3."""
    return 4 <= water / coffee <= 8 and 12 <= hours <= 20 and 1 <= dilution <= 3


def gate_ok(text: str) -> bool:
    return 1 <= len(text) <= CAP and text.strip() != "" and "\n" not in text


def main() -> None:
    for angle, c, w, h, d, text in CANDIDATES:
        yield_g = w - RETAINED_PER_G * c
        flag = "ok " if gate_ok(text) and numbers_ok(c, w, h, d) else "BAD"
        print(f"{len(text):4d} {flag} 1:{w / c:.0f} {h}h yield~{yield_g:.0f}g {angle}", file=sys.stderr)
    _, c, w, h, d, text = CANDIDATES[PICK]
    if not gate_ok(text):
        sys.exit(f"picked recipe fails the gate ({len(text)} chars, cap {CAP})")
    if not numbers_ok(c, w, h, d):
        sys.exit(f"picked recipe numbers out of zone: 1:{w / c:.1f}, {h}h, dilute 1:{d}")
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")  # local runs point this elsewhere
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
