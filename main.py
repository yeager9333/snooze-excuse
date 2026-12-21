"""Write the snooze-excuse entry line to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Five more minutes, please — I just got promoted in my dream "
    "and I haven't negotiated the salary yet."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
