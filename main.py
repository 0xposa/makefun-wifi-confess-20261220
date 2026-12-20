"""One Line: Your Wi-Fi Router Finally Confesses (make.fun entry).

Writes a single confession line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Python stdlib only.
"""

LINE = (
    "I don't die at 9 p.m. by accident — that's when you start 4K streaming, "
    "the baby monitor, and a video call with your mother, and I choose the "
    "only dignity left: blinking red until you unplug me like a coward."
)


import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
