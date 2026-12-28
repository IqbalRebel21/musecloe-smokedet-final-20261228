"""Smoke Detector Restaurant Review - final iteration.

Gate: /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) must be
UTF-8 text of 1 to 180 characters, one line, not only whitespace.

Judge criteria, most important first: (1) one-line restaurant review
in the voice of a kitchen smoke detector reacting to a dinner cooked
into disaster, (2) a real laugh fast, from the first few words,
(3) a vivid picture of the kitchen scene or ruined meal,
(4) universally relatable, (5) crisp and specific in every word.

Earlier rounds: R1 fanned the detector with a pizza menu ordered for
a date; R2 yanked the battery and let a third-date subplot deliver
the punchline. Both sat far outside the paid places. The diagnosis:
the date subplot dilutes the detector's voice, and the lines run
long. Neighbouring board titles that ranked far higher are shorter
and punchier, built on star / beep / ceiling devices.

Candidates drafted for this final (all counted programmatically,
all <= 180 characters):
 1. Zero stars. He waved a towel at me, called the blackened
    chicken 'Cajun,' then ate cereal over the sink - again, in his
    good shirt. (129)
 2. BEEP. Zero stars: toast cremated, towel-waving for dessert,
    and he still calls this 'cooking for one.' (102)
 3. Zero stars from the ceiling: he silenced me, served smoke as
    seasoning, then whispered, 'Don't tell Mom.' (105)
 4. One star. Garlic bread: cremated. Chef: waving a dish towel
    at the critic. His dating profile says 'great cook.' (112)
 5. BEEP BEEP. Zero stars: the salmon's black, the towel's
    flapping, and his smoke alarm is the only one who showed up
    for dinner. (126)
 6. Zero stars. He yanked my battery, called burnt pasta
    'al dente,' and set the table for one - again. (97)
 7. Zero stars. I screamed, he opened a window, the neighbors
    applauded - third night this week, and he still meal-preps.
    (115)
 8. BEEP. One star: steak smoked, sides cremated, chef in oven
    mitts applauding himself. The takeout app already knows. (115)
 9. Zero stars from above: he cooks, I scream, the cat leaves.
    Even the cat has standards - and a second home. (104)
10. One star. He burnt the toast, fanned me with the fire-safety
    leaflet, then ate it anyway to prove a point. (106)
11. Zero stars: chicken a la charcoal, chef fanning me with a
    pizza box - the box knows his order by heart. (101)

Pairwise pass (honest, internal only - not a judge score):
- Against the R2 line (128 chars, third-date subplot): every short
  candidate wins on criteria 1, 2 and 5, because the detector stays
  the critic from the first words and no second character steals
  the punchline.
- Candidate 4 (dating profile) and candidate 11 (pizza box) repeat
  the exact angles R1/R2 already lost with - date and pizza rescue -
  so both are cut despite reading well.
- Candidate 9 (the cat) is novel, but "he cooks" names no ruined
  meal, so it loses criterion 3 to any line with a specific dish.
- Candidate 7 (neighbours applaud, meal prep) is relatable but
  spends its words on the street, not the plate; criterion 3 again.
- Candidate 3 wins: "from the ceiling" matches the device the
  neighbouring board titles prove out, "he silenced me" is pure
  detector voice, and the second turn exposes the owner's status -
  a grown cook still hiding dinner from his mother - with the
  personal punch on the very last words. One refinement over the
  draft: "plated the chicken smoke-side up" replaces "served smoke
  as seasoning", because restaurant plating language ("sunny-side
  up") names a specific ruined dish and reads as a critic's phrase
  rather than a report. Final line: 112 characters.
"""

import os
from pathlib import Path

# Final selection: candidate 3, refined as described above.
REVIEW_LINE = (
    "Zero stars from the ceiling: he silenced me, plated the "
    "chicken smoke-side up, then whispered, 'Don't tell Mom.'"
)

MAX_CHARS = 180


def validate(line: str) -> str:
    """Enforce the gate locally before anything is written."""
    if not line.strip():
        raise ValueError("review line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("review line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"review line is {len(line)} characters, over {MAX_CHARS}"
        )
    line.encode("utf-8")  # must be encodable as UTF-8
    return line


def output_path() -> Path:
    """Write where the harness looks: $MAKEFUN_OUTPUT_DIR, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> None:
    line = validate(REVIEW_LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
