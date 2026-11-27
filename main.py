"""One Line of Earned Pride — entry writer.

Writes a single line (1-240 chars) to /output/entry.txt:
a quiet, earned moment of pride for a small person in a scene.
"""

import os

ENTRY = (
    "Eleven burnt loaves later, the apprentice baker pulled the twelfth "
    "from the oven, tapped its crust, and heard the hollow knock "
    "he'd been chasing since March."
)


def main() -> None:
    # The gate requires UTF-8 text of 1-240 chars, not only whitespace,
    # on a single line. Fail loudly here rather than shipping invalid output.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
