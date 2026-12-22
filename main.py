# SPDX-License-Identifier: MIT
import os

# Golden Forty-Five Decigram: 45g, 9.0g fragrance + 36g alcohol.
# Vanilla heaviest 1.5g, bergamot smallest 0.1g. Checkpoints 3.5/7.5/9.0.
RECIPE = (
    "Golden Forty-Five Decigram, a J'adore-inspired perfume for "
    "one 45g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 36g perfumer's alcohol, "
    "base first: vanilla 1.5g, musk 1.0g, cedar 0.6g, blackberry "
    "0.4g; scale checkpoint 3.5g, reweigh if it misses. Heart "
    "next: jasmine 1.1g, rose 0.9g, lily-of-the-valley 0.6g, "
    "tuberose 0.4g, plum 0.3g, freesia 0.3g, orchid 0.2g, violet "
    "0.2g; checkpoint 7.5g. Top last: pear 0.5g, magnolia 0.3g, "
    "melon 0.2g, peach 0.2g, mandarin 0.2g, bergamot 0.1g, "
    "smallest because it shouts; checkpoint 9.0g fragrance. If "
    "any supplier IFRA limit is lower, cut that note to the limit "
    "and top up with alcohol. Cap, shake daily the first week, "
    "cure cool and dark 28 days; paper-test day 7 and 21, pear "
    "first, jasmine-rose heart, vanilla-musk trail. Patch test "
    "one spray on your inner forearm, wait 24 hours, wash off if "
    "it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
