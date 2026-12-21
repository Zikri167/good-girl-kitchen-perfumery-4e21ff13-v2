"""Save and print the 50 g inspired-by kitchen perfumery recipe."""

import os

RECIPE = """Good Girl-Inspired Kitchen Perfumery: Original 50 g Batch
Original, from seven public notes only—not a brand formula. Batch: 50.0 g eau de parfum, 18% oils.
Tools: 0.1 g kitchen scale, dark glass bottle, coffee filter, funnel, spray bottle.
Carrier: perfumer's alcohol 41.0 g (carrier, not a note).
Cosmetic-grade oils: almond 1.2 g, coffee 1.4 g, tuberose 1.6 g, jasmine sambac 1.4 g, tonka bean 1.2 g, cacao 0.8 g, vanilla 1.4 g. Oils total 9.0 g; batch exactly 50.0 g; all amounts are weighable 0.1 g steps.
Almond/coffee open nutty-roasted; tuberose/jasmine sambac give a bright white-flower heart; tonka bean/cacao/vanilla form a warm sweet base.
Weigh oils in, add alcohol, cap, swirl 2 minutes until clear, date-label. Macerate 3 weeks cool/dark, swirling daily. Chill 4 hours, filter into spray bottle, cure 7 more days, test on paper before skin.
Safety: stay within each supplier's skin limit, patch-test inner elbow 24 hours, stop if red or itchy, keep from flame and eyes."""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    print(RECIPE)

if __name__ == "__main__":
    main()
