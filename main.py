import os

RECIPE = """\
Golden Hour - an original blend inspired by J'adore's public notes (one 10 ml bottle).

INGREDIENTS
Base: jojoba oil 8 g (fill to shoulder of bottle), cedarwood essential oil 2 drops, vanilla absolute 1 drop, blackberry fragrance oil 2 drops, musk fragrance oil 3 drops.
Heart: jasmine absolute 3 drops, lily-of-the-valley fragrance oil 3 drops, rose absolute 2 drops, tuberose absolute 1 drop, violet fragrance oil 1 drop, plum fragrance oil 1 drop.
Top: bergamot essential oil 4 drops, mandarin essential oil 3 drops, pear fragrance oil 2 drops, peach fragrance oil 2 drops, melon fragrance oil 1 drop, magnolia fragrance oil 1 drop.

MIXING (base to heart to top)
Pour the jojoba oil into the bottle, add the base notes, and swirl gently for a minute until the musk, vanilla, cedar and blackberry have dissolved. Add the heart notes one at a time, swirling after each, then finish with the top notes and cap the bottle. Macerate in a cool, dark cupboard for two weeks, inverting once a day, before first wear.

SAFETY
Patch test before wearing: dab one drop on your inner elbow and wait 24 hours for any redness or itch, and go easy on the bergamot and mandarin if your skin will see sunlight that day.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(RECIPE)
print(RECIPE)
