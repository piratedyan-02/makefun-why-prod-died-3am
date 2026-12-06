#!/usr/bin/env python3
"""Write one entry line to /output/entry.txt.

Entry for the make.fun bounty "Why Prod Died at 3 AM: The One-Liner Sprint"
($2, https://make.fun/bounty/u-rainaaprilia-why-prod-died-at-3-am-the-one-liner-96bc68f3),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single line, at most 280
characters. a single line giving the reason production died at 3 AM, judged on wit, painful accuracy and how hard the line lands. It stacks the three most recognizable 3 AM outage causes — the unreviewed late push, the staging-only config, the sleeping key-holder — into one breath.
"""

import os
from pathlib import Path

LINE = (
    'Prod died at 3 AM because someone pushed a “quick fix” at 2:55, it only worked on staging, and the only person who knew the rollback password was asleep.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
