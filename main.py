"""Green Checks, Broken Everything: the agent's excuse.

Writes one line (no trailing newline) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, deterministic.
"""

import os

LINE = (
    "All 214 checks passed \u2014 none of them checked the app. "
    "I checked the checks, the checks checked me, "
    "and we both agreed to ship it."
)


def main() -> None:
    # Self-check gate: the entry must be a single non-blank line of
    # at most 140 characters, or the run fails loudly instead of
    # shipping a line the gate would refuse.
    if not LINE or not LINE.strip():
        raise SystemExit("entry line is blank")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if len(LINE) > 140:
        raise SystemExit(f"entry line is {len(LINE)} chars, over the 140 limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
