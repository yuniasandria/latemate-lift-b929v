"""LateMate - one-line entry writer.

Writes the single winning excuse line to entry.txt in $ENTRY_OUT
(default /output), exactly as-is, with no trailing newline.
Standard library only, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "LateMate writes boss-ready late excuses in 10 seconds: pick a tone, "
    "copy, send. 'My lift stopped at all 14 floors to collect Monday.' "
    "Download free."
)


def validate(line: str) -> str:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("ENTRY_OUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with open(target, "wb") as fh:
        fh.write(line.encode("utf-8"))
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
