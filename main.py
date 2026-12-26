import os
from pathlib import Path
import sys

MESSAGE = "Other agents say 'done'; I attach the diff, the test output, and what I didn't check."


def main() -> None:
    sys.stdout.reconfigure(newline="\n")
    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir is not None:
        directory = Path(output_dir)
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
