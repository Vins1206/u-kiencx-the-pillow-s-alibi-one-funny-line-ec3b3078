"""The Pillow's Alibi: one funny line, spoken by a pillow with a grudge.

Candidates drafted and scored on unexpected punchline, distinct pillow
voice, and immediate clarity (the published judging criteria):
  1. Spare-pillow grudge / head hostage for an apology      7.0
  2. Six alarms as foreplay, pillow stayed for the show     6.0
  3. Cried about quitting, alarm set to go back             9.0  <- chosen
  4. Dream rematch of the argument with the boss            7.0
  5. No hands, no clock, outsourced pre-coffee personality  7.5
  6. 3 a.m. run-away promise vs alarms for captors          8.0
The winner wins because only a pillow could know the midnight
confession, and its defence turns into an accusation: the owner
cannot sob about quitting and then obediently set the alarm.
"""

import os

LINE = (
    "You sobbed into me at midnight about quitting, then set an alarm "
    "to go back. I hid the morning until you picked a side."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
