"""Write an original inspired-by Baccarat Rouge 540 home recipe.

The text is built only from the published note list. It is not the
commercial Maison Francis Kurkdjian formula.
"""

import os

RECIPE = """BR540 AT HOME — 25 ml extrait, 20% (original inspired-by blend, not MFK's formula)
Get amberwood, ambroxan, ethyl maltol from a perfumery supplier, the rest from an oil shop. Concentrate = 100 drops (about 5 ml), base then heart then top, swirling between:
BASE: fir balsam absolute 10, cedarwood oil 8, ethyl maltol 10% (sugar-cane sweetness) 12, atranol-free oakmoss 10% 4.
HEART: amberwood 28, ambroxan 10% (ambergris warmth) 16.
TOP: saffron tincture 12, jasmine absolute 10% 10.
Macerate undiluted 21 days in a capped amber bottle, cool and dark, swirling daily, until saffron-jasmine sinks into the amberwood-balsam spine.
Add 20 ml 95% perfumer's alcohol slowly while swirling: 25 ml at 20%. Rest 7 days; settled when a blotter is sweet-ambery, no raw alcohol blast. Filter only if cloudy.
Wear 2 sprays on pulse points, no rubbing. Store upright, cool, dark.
Safety: patch-test 24 h, keep oakmoss low, not on broken skin; flammable — mix ventilated, away from flame and children."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
