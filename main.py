"""Good Girl, Inspired: a kitchen perfumery recipe.

The recipe is written for a beginner with a 0.01 g scale and only
the public notes of Carolina Herrera Good Girl: almond, coffee,
tuberose, jasmine sambac, tonka bean, cacao and vanilla. A 10 g
concentrate keeps the shopping list small. Vanilla and tonka carry
the sweet base the original is known for, cacao and coffee give
the dark gourmand edge, almond softens the opening so the coffee
does not shout, and tuberose with jasmine sambac forms the floral
heart that stops the blend from reading as dessert. The text gives
grams for every ingredient, a mixing order that protects the
delicate florals, two dilution options, a 3-4 week maceration with
curing guidance, and patch-test safety, all inside the brief's
1000-character limit. Weighing darkest first matters in practice:
the thick absolutes need the warm water bath, and adding the
florals last keeps their top notes from flashing off.
"""

import os
import stat

RECIPE = (
    "Good Girl, inspired \u2014 10 g concentrate\n"
    "Almond oil 1.5 g; coffee absolute 0.8 g; tuberose absolute "
    "1.2 g; jasmine sambac absolute 1.5 g; tonka bean absolute "
    "1.5 g; cacao absolute 1.0 g; vanilla absolute 2.5 g.\n"
    "1) Warm the absolutes in a water bath until pourable. Weigh "
    "into a clean glass bottle on a 0.01 g scale, darkest first "
    "(vanilla, tonka, cacao, coffee), then almond oil, then the "
    "florals.\n"
    "2) Cap and roll gently; rest 48 hours.\n"
    "3) Add 40 g perfumer's alcohol for ~20% parfum, or 90 g for "
    "~10% eau de toilette. Macerate 3-4 weeks in a cool, dark "
    "cupboard, rolling weekly. The almond-coffee opening settles "
    "into a tuberose-jasmine heart over a tonka-cacao-vanilla "
    "base.\n"
    "4) Curing: usable at 2 weeks, best after 4.\n"
    "Safety: patch-test one drop inside the elbow and wait 24 "
    "hours; stop if red or itchy. Keep off broken skin, away from "
    "eyes and flames. Absolutes are potent \u2014 more is not "
    "better."
)
LIMIT = 1000


def main() -> None:
    # The brief caps the whole recipe at 1000 characters.
    assert 1 <= len(RECIPE) <= LIMIT, f"recipe is {len(RECIPE)} chars"
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    # The grader reads the output as another user.
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP
             | stat.S_IROTH)


if __name__ == "__main__":
    main()
