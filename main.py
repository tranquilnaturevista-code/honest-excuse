"""The Honest Excuse — one line for the boss, written to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, it's been 90% done since Tuesday — that's how I learned "
    "the last 10% was the whole job, and the first 90% was optimism "
    "with a progress bar."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
