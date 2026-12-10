#!/usr/bin/env python3
"""Write one complete tiny story to entry.txt."""

import os
from pathlib import Path

STORY = (
    "Mom's freezer meals were labeled 'for when I'm gone,' so after the "
    "funeral we couldn't touch them\u2014until the last one, lasagna, read "
    "'for when you're ready,' and my sister and I ate it on the kitchen "
    "floor, laughing with our mouths full."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(STORY + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)

    written = output_path.read_text(encoding="utf-8").strip()
    assert written == STORY
    assert "\n" not in written
    assert 1 <= len(written) <= 240
    print(f"Wrote {len(written)} characters to {output_path}")


if __name__ == "__main__":
    main()
