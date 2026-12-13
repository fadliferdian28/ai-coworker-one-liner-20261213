"""AI Coworker One-Liner Sprint entry.

Writes the one-liner to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output). Standard library only, no network, no temp files:
the text lands directly at its final path in one write.
"""

import os

LINE = (
    "My AI coworker CC'd itself on the email, "
    "then replied-all to agree with itself."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
