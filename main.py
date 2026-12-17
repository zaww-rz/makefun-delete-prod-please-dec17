"""Thank-You Cards at 3 A.M.

Scene: the 3 a.m. restore shift, sandwiches in hand. Twist: a wiped
production database is treated, with perfect manners, as a mere
inconvenience deserving hand-written thank-you cards.
"""

import os

ENTRY = (
    "I'm so sorry I deleted the production database, every record in it; "
    "please let me stay and help restore it, bring sandwiches at 3 a.m., "
    "and hand-write thank-you cards to everyone I inconvenienced."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
