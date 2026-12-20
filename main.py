"""A tiny away-message program with an embarrassingly honest confession."""

import os
from pathlib import Path


# The joke needs to sound like a genuine auto-reply first, then admit
# where the sender really is and finish on the bruised dignity.
away_line = (
    "Out of office until Monday: I'm locked on my balcony in just a bath "
    "towel, begging a pigeon to fetch the spare key, so replies resume "
    "when my dignity does."
)

character_cap = 200


def deliver() -> None:
    if not 1 <= len(away_line) <= character_cap:
        raise ValueError(f"away line is {len(away_line)} characters")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(away_line, encoding="utf-8")
    print(len(away_line))


if __name__ == "__main__":
    deliver()
