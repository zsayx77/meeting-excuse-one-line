"""Funniest one-line excuse for falling asleep in a meeting.

Obvious lines rejected as already certain to be in the field:
resting my eyes; this meeting could have been an email; meditating
with my eyes closed; my coffee had not kicked in; dreaming about
the quarterly report. The entry instead uses one concrete detail:
counting action items like sheep, dozing off at item six, and
waking up owning items seven through nine. The numbered items make
the consequence specific, and the punchline lands on the last word
group rather than explaining the joke.
"""

import os

EXCUSE = (
    "Sorry \u2014 I counted action items instead of sheep, "
    "dozed off at six, and woke up owning seven through nine."
)


def write_entry() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
        return path
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
        return path


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    write_entry()


if __name__ == "__main__":
    main()
