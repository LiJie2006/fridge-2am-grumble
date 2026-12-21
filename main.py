"""One-line entry for the make.fun bounty: What the Fridge Grumbles at 2 AM."""

import os
from pathlib import Path

ENTRY = (
    "It's 2 AM, someone's staring into me again, and somehow "
    "I'm still the one who gets blamed for the leftovers."
)


def main() -> None:
    # Print the entry and, when asked, save it for the grader.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        (Path(output_dir) / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
