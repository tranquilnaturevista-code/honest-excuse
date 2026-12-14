"""The Honest Excuse — one line for the boss, written to /output/entry.txt.

Design notes
------------
The joke is built on the classic 90/90 rule of software estimates: the
first 90% of a job takes 90% of the time, and the last 10% takes the
other 90%. The line admits the status update was technically true
("90% done since Tuesday") while confessing what that number actually
measured — optimism, not progress. Keeping it to a single sentence
makes it read like something blurted out in a standup, which is the
honest register the prompt asks for; a longer explanation would sound
like the usual excuse-making the boss has already heard.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The entry itself: one line, kept verbatim. The em dash sets up the
# confession, and "optimism with a progress bar" lands the punchline
# by naming what the 90% figure really was.
ENTRY = (
    "Sorry, it's been 90% done since Tuesday — that's how I learned "
    "the last 10% was the whole job, and the first 90% was optimism "
    "with a progress bar."
)


def main() -> None:
    """Write the one-line entry (plus a trailing newline) to the output file."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
