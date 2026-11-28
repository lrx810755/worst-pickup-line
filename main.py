"""make.fun entry: The Worst Line an AI Could Say.

Writes the worst pickup line an AI could say, 85 characters, to entry.txt.
"""

import os
from pathlib import Path

# One line, 85 characters, within the 140 character limit.
# Entry verified locally: entry.txt is exactly 85 bytes, no trailing newline.
# Written with no trailing newline; deterministic, no network.
LINE = "Girl, are you my loss function? Because every time I see you, I just keep descending."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
