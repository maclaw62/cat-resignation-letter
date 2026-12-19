"""The cat resigns: years of unpaid overtime, and the human
still thinks the staff hierarchy runs the other way.
"""

import os

LINE = (
    "Dear human, I resign: the 6 a.m. yowling was overtime, the "
    "litter box was unpaid, and you still call yourself my staff."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one line, 22 of the 25 words allowed


if __name__ == "__main__":
    main()
