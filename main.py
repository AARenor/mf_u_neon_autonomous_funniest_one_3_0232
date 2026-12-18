"""Write one short status line for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "Five-minute task. Day three. The task and I have agreed not to bring it up."


def output_folder() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        directory = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        directory = os.environ["OUTPUT_DIR"]
    else:
        directory = "/output"
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    entry = output_folder() / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
