#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line.

Writes one funny line (at most 160 characters) to /output/entry.txt:
the New Year's resolution the writer already broke, and how.

Drafting notes (kept in the source so the choice is auditable):
the judge weighs, in order, staying on subject, the instant laugh,
punchiness, relatability and originality.  So the line has to name a
resolution, confess the breach, and land its turn on the last words.
Candidates considered while drafting:

  1. Gym in February -- the classic cliche, every second entry will
     say some version of it, so it loses on originality.
  2. The $90 savings planner -- a decent twist, but it needs a beat
     of arithmetic before it is funny.
  3. Yelling at the microwave -- punchy, but patience is a vaguer
     resolution and the breach is not really a breach.
  4. No phone in bed, broken by searching how to keep resolutions
     from bed -- specific, true to ordinary life, and the last two
     words are the confession.  This is the one.
"""

# The chosen line, assembled from its beats so each beat can be
# tightened on its own: the vow, the moment it broke, the act that
# broke it, and the two-word landing.  Second pass: the vow became a
# colon premise ("My resolution: no phone in bed.") because it reads
# faster than a subordinate clause, and the breach picked up a date
# (January 2nd) so "already broke" is in the line, not just implied.
VOW = "My resolution: no phone in bed."
BREACH = "Broke it January 2nd at 2:14 a.m.,"
ACT = "Googling 'how to keep a New Year's resolution'"
LANDING = "from bed"

import os

MAX_CHARS = 160


def build_line():
    """Join the beats into the single confession line."""
    return f"{VOW} {BREACH} {ACT} — {LANDING}."


def validate(line):
    """Mirror the gate: UTF-8 text, 1-160 characters, not blank."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over {MAX_CHARS}")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8
    return line


def output_path():
    """The grader mounts /output; locally, fall back to ./output."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def write_entry(line, path):
    """Write the line plus one trailing newline, readable (0644).

    A fixed filename opened directly keeps normal permissions; a
    tempfile would be created 0600 and the grader could not read it.
    """
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass  # some mounts ignore chmod; the content still counts
    return path


def main():
    line = validate(build_line())
    write_entry(line, output_path())
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
