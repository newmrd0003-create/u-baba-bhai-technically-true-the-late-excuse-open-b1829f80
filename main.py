"""Technically True: The Late Excuse Open — entry writer.

Writes ENTRY (one line, at most 180 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
The claim is technically true: that departure time really is "on time"
for someone who lives closer. No stock traffic, no alarm, no invented
event — the dash holds the deadpan beat and it snaps shut on "closer".
"""

import os

ENTRY = "Sorry I'm late. I left on time — for someone who lives closer."

assert "\n" not in ENTRY, "entry must be a single line"
assert len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, limit is 180"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
