"""One-line excuse from the Wi-Fi itself.

Draft thinking: generic router jokes (weak signal, need a reboot) will
fill this field, so the line needs specifics a judge can picture: a
named victim, an exact device count, the neighbour's microwave as the
trigger, and a smug moral choice by the router. The twist is that the
drop was deliberate triage -- the baby monitor mattered more than the
ranked match -- so the consequence lands on Dave personally.
"""

import os

ENTRY = (
    "I didn't drop you, Dave — I blinked red, counted 47 devices and your "
    "neighbour's burrito in the microwave, and kept the baby monitor alive "
    "instead of your ranked final."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
