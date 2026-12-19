"""Write the Kitchen Perfumery entry text to /output/entry.txt."""

import os

ENTRY = """Inspired-by Black Opium, beginner perfume: 50.0g at 20%.

Use a 0.1g kitchen scale. Concentrate, 10.0g:
2.4g black coffee absolute
2.2g vanilla absolute
0.9g jasmine absolute
0.9g orange blossom absolute
0.9g pear accord
0.4g pink pepper essential oil
0.8g patchouli essential oil
1.5g cedarwood essential oil
Plus 40.0g perfumer's alcohol. Total 50.0g.

Method: Warm thick absolutes in warm water 5 minutes to pour. Tare a clean 70 ml dark glass bottle on the scale. Add base first (cedarwood, patchouli), then heart (coffee, vanilla, jasmine, orange blossom), then top (pear, pink pepper), taring after each. Add alcohol, cap, shake 30 seconds. Label name and date. Macerate dark 3 weeks, shaking daily in week 1. If cloudy, coffee-filter into a clean bottle. Cure 1 more week.

Safety: Work ventilated. Patch-test a drop inside the elbow; wait 24-48 hours. Stop if red, itchy, or burning. Avoid broken skin. Keep from flames and eyes; do not swallow. Inspired-by recipe, not the original formula."""


def main():
    if os.path.isdir("/output"):
        path = os.path.join("/output", "entry.txt")
    else:
        path = os.path.join(os.getcwd(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
