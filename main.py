#!/usr/bin/env python3
"""One-line late excuse: the goose toll booth.

The joke treats a stubborn goose parked in the driveway as a tiny
toll collector: the driver is not stuck in traffic, just politely
unable to pay the only currency a goose accepts, which is bread.
Trimmed so every word earns its place; the punch lands once, in
the final clause, and it stays sayable to a boss with a straight
face.
"""

from pathlib import Path

LINE = (
    "Sorry I'm late, a goose set up in my driveway like a toll "
    "booth and I had no bread to pay with."
)


def main() -> None:
    text = LINE + "\n"
    try:
        Path("/output/entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
