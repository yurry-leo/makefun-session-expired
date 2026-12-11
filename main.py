#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Entry for make.fun bounty
https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e

The program writes exactly one line -- a funny, painful rewrite of the
"your session has expired, please log in again" notice -- to
/output/entry.txt, which is what the make.fun program/v1 harness reads
and gates (UTF-8, 1-199 characters, not only whitespace).

For robustness it also honours the generic batch layout: if /input holds
<id>.in files, the same line is written to /output/<id>.out for each.
Standard output is a local-testing convenience only; the harness does
not read it.
"""

import os

LINE = (
    "Your session has expired \u2014 please log in again. "
    "Your unsaved work held on until the very last second, "
    "then decided it wasn't worth saving \u2014 just like you did."
)

# The gate counts characters: the line must be 1-199 chars, one line.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    input_dir = os.environ.get("INPUT_DIR", "/input")
    os.makedirs(output_dir, exist_ok=True)

    # Primary path: the harness reads /output/entry.txt.
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

    # Generic batch path: one answer file per input case, same line.
    if os.path.isdir(input_dir):
        for name in sorted(os.listdir(input_dir)):
            if name.endswith(".in"):
                case = name[:-3]
                with open(
                    os.path.join(output_dir, case + ".out"), "w", encoding="utf-8"
                ) as f:
                    f.write(LINE)

    # Local-testing convenience only; the harness does not read stdout.
    print(LINE)


if __name__ == "__main__":
    main()
