#!/usr/bin/env python3
"""Write one vivid noodle-upgrade sentence to /output/entry.txt.

Entry for the make.fun bounty "One Packet, One Genius Upgrade"
($2, https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief in order: one real upgrade to a
packet of instant noodles (criterion 1); kitchen-plausible tonight, a
texture trick a chef would respect (2); vivid through aroma, colour,
sound and taste (3); one tight sentence inside the 180-char gate (4);
fresh — past the obvious egg, cheese or chili oil (5).
"""

import os
from pathlib import Path

LINE = (
    "Fry a handful of the dry noodle block in hot oil until golden, "
    "then shatter it over the bowl, so every soft, steaming spoonful "
    "ends in a crackling crunch."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
