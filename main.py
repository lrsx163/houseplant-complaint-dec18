"""Houseplant's one-line complaint.

Candidates considered:
1. Decorative stick / free home makeover - clear, but the punchline explains itself.
2. Updated my will, cactus gets everything - strong wounded dignity, slightly formal.
3. Drooping as a reenactment of commitment issues - good voice, weaker plant detail.
4. Houseplant to house ghost haunting the windowsill - atmospheric, less of a laugh.
5. Leaves filed for divorce, you keep the pot - tight, but divorce jokes are familiar.
6. Told the other plants you are a desert with Wi-Fi - surprising image, real text voice.
7. Photosynthesize your apology - neat plant word, a little abstract.
8. Low maintenance to crime scene with leaves - punchy, but no direct address.
9. Will with custody of the empty pot - strong closer, longer setup.
10. Cactus winced at desert with Wi-Fi - combines 6 with a desert expert reacting.
11. Even the cactus texted yikes - very tight, but thinner voice.

Chosen direction: candidate 10, for explicit week-without-water framing,
a gossiping-plant voice, and a final visual reaction instead of explanation.
"""

import os

ENTRY = "Day 7 without water: I told the cactus you're a desert with Wi-Fi, and even he winced."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
