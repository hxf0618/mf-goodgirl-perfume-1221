"""Good Girl-inspired kitchen perfumery recipe (limit: 1000 characters).

Formulation check (30.0 g batch, 18% concentrate):
- Top: almond 0.4 g + coffee 0.7 g = 1.1 g (bright, bitter opening)
- Heart: tuberose 0.8 g + jasmine sambac 0.8 g = 1.6 g (white-floral core)
- Base: tonka bean 0.8 g + cacao 0.7 g + vanilla 1.2 g = 2.7 g (sweet dry-down)
- Concentrate total 5.4 g; perfumer's alcohol 24.6 g; 5.4 / 30.0 = 18%.
Only the seven public notes are used; the alcohol is the carrier, not a note.
Amounts are all >= 0.4 g so a 0.1 g kitchen scale can weigh them, and the
recipe tells beginners to obey each supplier's IFRA/usage limit, patch-test,
and macerate four weeks before judging the result.
"""

import os

RECIPE = """Good Girl-Inspired Perfume (inspired-by, not original)
30g batch, 18% concentrate. Perfume-grade oils/absolutes only (no kitchen extracts); obey each supplier's IFRA limit and lower anything above it.
Top: almond 0.4g, coffee 0.7g.
Heart: tuberose 0.8g, jasmine sambac 0.8g.
Base: tonka bean 0.8g, cacao 0.7g, vanilla 1.2g.
Carrier: perfumer's alcohol (96% ethanol) 24.6g.
Mix: tare a clean glass bottle on a 0.1g scale. Add base, then heart, then top; swirl 30 seconds. Add alcohol, cap, shake 1 minute. Label date and grams.
Macerate: keep capped in a cool, dark cupboard 4 weeks; shake daily in week 1, then weekly. Test on a paper strip at weeks 2 and 4: coffee/almond open first, white flowers bloom next, vanilla-tonka-cacao linger. Rest 48 hours after any adjustment before retesting.
Safety: flammable—keep from flames, eyes, broken skin, children; never ingest. Patch-test one drop on inner elbow, wait 24 hours, stop if redness, itching or burning occurs. Wear gloves; wash hands after."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    concentrate = 0.4 + 0.7 + 0.8 + 0.8 + 0.8 + 0.7 + 1.2
    assert abs(concentrate - 5.4) < 1e-9
    assert abs(concentrate + 24.6 - 30.0) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
