#!/usr/bin/env python3
"""Entry for make.fun "Your Job in 2027: The Sharpest Line".

Writes a single line -- one prediction/roast about what AI does to a
specific kind of work by 2027 -- to /output/entry.txt.

Chosen job: paralegal. The line's teeth come from a real, documented
phenomenon: AI-written legal briefs citing case law that does not exist
(the Mata v. Avianca sanctions case made this famous). "Bill hours" is
the insider detail -- paralegals live on billable hours, so the roast
is that AI doesn't kill the job, it turns it into paid babysitting of
a confident liar. One sentence, one beat, 84 characters, no setup.

Shortlist considered and rejected (kept here so the choice is auditable):
- Radiologist: "paid to catch the AI's mistakes and fired the first
  time they do" -- strong paradox, but the insider detail is thinner.
- Junior developer: "approving AI code they couldn't write and
  debugging bugs they can't see" -- good, but two beats in one line.
- Recruiter: "interview candidates an AI already rejected for reasons
  no one can explain" -- plausible, but the detail is generic.
The paralegal line won because "bill hours" + fake case citations is
a detail only someone who does that work would think of, and the
claim is verifiably true to how the work is really done.
"""

import os

LINE = "By 2027, paralegals will bill hours checking AI briefs for cases that never existed."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text and not text.isspace(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
