"""Emit an original inspired-by candle recipe as entry.txt.

One 216 g jar candle: 200 g wax plus a 16 g (8%) fragrance load split
across the public mahogany, teakwood, oak and lavender notes, with
weighable amounts, first-timer steps, a 10-day cure and a safety note.
"""

import os

ENTRY = """Mahogany Hearth (original inspired-by blend, not the proprietary formula)
One 216 g candle in a 250 ml heatproof jar, 75 mm wide.
Wax: 200 g soy-coconut container wax.
Fragrance load 8% of wax = 16 g total: rich mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g.
Wick: one cotton-core CD-10 wick (about 1 g), for a 75 mm jar.
1. Stick the wick to the jar centre; warm the jar so wax sets smoothly.
2. Melt wax in a double boiler to 75 C, stirring; never over a direct flame.
3. Off the heat, cool to 60 C, add all 16 g fragrance, stir gently 2 minutes so it binds without bubbles.
4. At about 55 C pour slowly down the jar side, centre the wick with a clothespin, cool undisturbed 4 hours.
5. Cure 10 days lidded, away from sunlight, before first burn; the woods deepen, lavender softens.
Safety: trim wick to 5 mm before each burn, burn at most 4 hours on a heatproof surface, never leave it unattended."""


def emit() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    emit()
