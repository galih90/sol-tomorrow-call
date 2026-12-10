"""SOL Tomorrow: The Sharpest One-Line Call.

Prints one fixed, checkable SOL price call for tomorrow and writes the
exact same bytes to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Gate: the entry must be exactly one non-blank line of 70-140
characters. This entry is 84 characters, so it passes with margin on
both sides.

Determinism: the prediction is a literal string fixed at build time.
The program takes no input, reads no clock, no randomness and no
network (stdlib only), so every run — today, tomorrow, on any machine —
produces byte-identical output. Nothing about the result can change
after the build.

Price grounding (CoinGecko public API, read 10 Dec 2026 07:25 WIB):
SOL $62.04, 24h range $58.91-$63.16, +3.5% over 24h. The call targets
$64.00 — a break above the $63.16 24h high — on the strength of buyers
defending the $62 level after the bounce off the $58.91 low.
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
