"""One Line: The Fridge at Midnight.

Writes a single-sentence entry to /output/entry.txt.
Deterministic, offline, standard library only.
"""

import os

# Setup (only water) -> payoff (handfuls of shredded cheese) -> final twist.
LINE = (
    "I open the fridge at midnight for water and leave eating shredded "
    "cheese by the handful, like a raccoon with a lease."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(LINE)
    except OSError:
        # Local fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8", newline="") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
