#!/usr/bin/env python3
"""Write the dog's one-line Yelp review to /output/entry.txt."""

import os

# Draft candidates considered (stars = Yelp rating, joke must land early):
# 1. Vacuum he himself summons / warm dent in the sofa.
# 2. Dave, glowing rectangle till 2am, apologises to my forehead.
# 3. Paw on her knee at 9, crisps moved closer, "we're both weak".
# 4. Cheese hidden in his pocket, bathroom toll, Mrs. Patel next door.
# 5. Ball thrown, better stick returned, warm feet under the blanket.
# 6. Bin locked like a bank, one sock on the stairs as tribute.
# 7. Phone calls rehearsed in the shower, "circling back" to the mirror.
# 8. "Last bite" of toast given away every morning (see final below).
# 9. Apologises to chairs, chewed slipper kept by the door for luck.

# Picked #8: one exact morning ritual (chipped green plate, "last bite"),
# the joke lands in the first clause, and the verdict is pure dog logic --
# he lies daily, in my favour, so loyalty follows.
LINE = (
    "\u2605\u2605\u2605\u2605\u2606 Every morning he tells his toast "
    "'last bite,' gives it to me off the chipped green plate, then glares "
    "at his hand like it betrayed him. I'd follow this liar anywhere."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
