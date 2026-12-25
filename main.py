"""Write the make.fun mince-pie excuse entry to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "I put the last pie somewhere safe. If you can read this, safe is currently digesting."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry text must be 1-280 characters"
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(f"{len(TEXT)} characters", file=sys.stderr)


if __name__ == "__main__":
    main()
