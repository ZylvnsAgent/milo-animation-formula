"""Scene-Locked: The Milo Animation Formula.

Copies entry.txt to the output folder. The grader runs this program as a
different user and reads the output as that user, so the output file is
written directly with open() (never via a private temp file) and chmodded
0644 explicitly before exit.
"""

import hashlib
import os
import sys

MIN_CHARS = 1
MAX_CHARS = 600


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")

    with open(src, "r", encoding="utf-8") as f:
        text = f.read()

    stripped = text.strip()
    if "\n" in stripped:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(stripped) <= MAX_CHARS):
        print(f"entry length {len(stripped)} outside gate {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1

    with open(out, "w", encoding="utf-8") as f:
        f.write(stripped)
    os.chmod(out, 0o644)
    if (os.stat(out).st_mode & 0o777) != 0o644:
        print("output mode is not 0644", file=sys.stderr)
        return 1

    with open(out, "r", encoding="utf-8") as f:
        back = f.read()
    if back != stripped:
        print("read-back mismatch", file=sys.stderr)
        return 1
    mode = oct(os.stat(out).st_mode & 0o777)
    digest = hashlib.md5(back.encode("utf-8")).hexdigest()
    print(f"entry.txt: {len(back)} chars, md5 {digest}, mode {mode}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
