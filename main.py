"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes one funny line (113 characters, inside the 1-200 gate), in the
alarm clock's own voice, to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). Stdlib only, no network.
"""

import os

ENTRY = (
    "I did wake you at seven; you hit snooze, so I filed it under "
    "'declined' and went back to sleep out of solidarity."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
