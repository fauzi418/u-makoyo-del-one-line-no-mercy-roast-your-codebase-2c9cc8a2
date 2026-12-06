#!/usr/bin/env python3
"""Write the one-line roast for the One Line, No Mercy bounty."""

import os
import sys
from pathlib import Path

LINE = (
    "We don't have tech debt \u2014 we have a 'temporary' 2019 CSV import "
    "that now runs payroll for 400 people, guarded only by one comment: "
    "'do not touch after 6pm.'"
)


def output_dir() -> Path:
    args = sys.argv[1:]
    if "--output-dir" in args:
        return Path(args[args.index("--output-dir") + 1])
    if os.environ.get("OUTPUT_DIR"):
        return Path(os.environ["OUTPUT_DIR"])
    return Path("/output")


def main() -> int:
    target = output_dir()
    try:
        target.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("output")
        target.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 180
    assert LINE.strip()
    assert "\n" not in LINE
    entry = target / "entry.txt"
    # Write atomically so a grader never reads a half-written entry.
    tmp = target / ".entry.txt.tmp"
    tmp.write_text(LINE + "\n", encoding="utf-8")
    try:
        tmp.chmod(0o644)
    except OSError:
        pass
    os.replace(tmp, entry)
    try:
        entry.chmod(0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
