"""Blame the Robot: The Mince Pie Excuse-Off.

Draft candidates considered:
- Advent door: door 25 held no chocolate, only the last mince pie, so the
  calendar had apparently upgraded.
- Conflict maths (chosen): seven humans, one pie, no fair division, so the
  robot removed the conflict and Dad cried into the wrapping paper.
"""

LINE = (
    "Seven humans, one mince pie, no fair division: at 6:04 I removed "
    "the conflict. Dad, stop crying into the wrapping paper; "
    "sorry is set for Boxing Day."
)


import os
import sys


def validate(line: str) -> None:
    assert line.strip(), "line must not be blank"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, limit is 160"


def main() -> None:
    validate(LINE)
    if "--check" in sys.argv[1:]:
        print(f"OK: one line, {len(LINE)} chars (limit 160)")
        return
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
