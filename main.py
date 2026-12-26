"""Funniest one-line excuse for falling asleep in a meeting.

Obvious lines rejected as already certain to be in the field:
resting my eyes; this meeting could have been an email; meditating
with my eyes closed; my coffee had not kicked in; dreaming about
the quarterly report. The entry instead uses one concrete detail:
counting action items like sheep, with the punchline that waking
up means owning the next three items on the list.
"""

import os

EXCUSE = (
    "Sorry, I counted action items instead of sheep "
    "and woke up owning three of them."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
