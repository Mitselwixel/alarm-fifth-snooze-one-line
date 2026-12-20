#!/usr/bin/env python3
"""Write the alarm clock's fifth-snooze text to the output file.

The joke treats the blanket as a hostage-taker and the one sock
sticking out from under it as the sole witness willing to testify,
so the punchline lands on the final word.
"""

import os
from pathlib import Path

LINE = (
    "Fifth snooze: I'm telling your boss the blanket took you "
    "hostage. Your one sock outside it has agreed to testify."
)


def main() -> None:
    if not 1 <= len(LINE) <= 139:
        raise ValueError("entry must be 1-139 characters")
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one non-empty line")

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)

    old_umask = os.umask(0o022)
    try:
        output_path.write_text(LINE + "\n", encoding="utf-8")
    finally:
        os.umask(old_umask)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
