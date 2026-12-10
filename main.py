"""SOL Tomorrow: The Sharpest One-Line Call.

Prints one fixed, checkable SOL price call for tomorrow and writes the
exact same bytes to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Stdlib only. No network, no randomness, no clock: the prediction was
fixed at build time, so every run is byte-identical.
"""

import os

ENTRY = "$64.00 — SOL clears the $63.16 24h high as buyers defend $62 after the +3.5% bounce."


def main():
    line = ENTRY + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(line, end="")


if __name__ == "__main__":
    main()
