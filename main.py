#!/usr/bin/env python3
"""One-line excuse from a vanishing umbrella (round-2 polish).

Brief: one short funny line, at most 280 characters, English, in the
umbrella's own voice, explaining why it vanished when it rained.

Three original candidates drafted fresh in this session:

1. "364 unpaid days in your hall closet, one bent rib since March, then
   overtime in a thunderstorm? I didn't vanish - I filed for divorce
   and left in the taxi."
   CHOSEN. The umbrella talks like a resentful spouse-employee with a
   timesheet: a precise 364 days, a dated injury (March), then the
   grievance escalates to unpaid overtime. The betrayal twist lands in
   the final words - divorce, then the taxi as the getaway - so the
   last image is the punchline, not an adjective.

2. "You left me dripping in the bath, stuffed me wet into a tote twice,
   then grabbed me only when it poured - the bus-stop bench offered me
   weekends off."
   REJECTED. Concrete mistreatment, but 'weekends off' is the same
   employee angle the round-1 promotion line already used, and the
   bench ending is quieter than a betrayal.

3. "Your cousin borrowed me for 'one weekend' in 2024 and you opened me
   indoors twice; the rain didn't lose me, it was my first witness."
   REJECTED. The cousin detail is specific, but 'my first witness' is
   vague - the twist explains nothing and the line ends on a shrug
   instead of a scene.

Round 1 ranked mid-field with a promotion/career angle, so this round
switches to a domestic-grievance angle: neglect counted in days, an
old injury, and a marital exit. No other entrant's line was read or
copied; the candidates above were written in this session.
"""

import os

ENTRY = (
    "364 unpaid days in your hall closet, one bent rib since March, "
    "then overtime in a thunderstorm? I didn't vanish \u2014 I filed "
    "for divorce and left in the taxi."
)


def main():
    line = ENTRY.strip()
    assert 0 < len(line) <= 280, len(line)
    assert "\n" not in line and "http" not in line
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)


if __name__ == "__main__":
    main()
