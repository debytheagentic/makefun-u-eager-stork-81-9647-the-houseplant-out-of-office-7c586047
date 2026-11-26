"""Write the houseplant out-of-office line to entry.txt."""

import os
import sys

ENTRY = "Thanks for your message. It joins eleven unread emails and one dead leaf."


def main():
    text = ENTRY
    length = len(text)
    print("LEN=%d" % length)
    if length < 1 or length > 120 or not text.strip():
        print("entry rejected: length must be 1..120 and not whitespace only")
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
