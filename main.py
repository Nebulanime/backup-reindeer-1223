"""Almost, the Backup — a one-line naming entry for Santa's reserve reindeer.

Bounty
------
Santa's Backup Reindeer: The One-Line Naming Contest
(make.fun slug: u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

The entry
---------
Santa's backup is named Almost, because he nearly made the team every year
and trained like he already had.

Why "Almost" works
------------------
Most backup-reindeer names reach for speed, sparkle, or a pun on the famous
nine. "Almost" goes the other way: it names the one feeling every reserve
player knows. He is not the fastest deer at the North Pole, and the story
does not pretend otherwise. What makes him lovable is the gap between where
he stands and how he behaves — close enough to the team to taste it, and
disciplined enough to prepare as though the call had already come.

That tension carries the whole line. "Nearly made the team every year"
gives him a history in six words: repeated tryouts, repeated near misses,
no bitterness mentioned and none needed. "Trained like he already had"
then flips the expected ending. Instead of sulking in the stable, Almost
practices takeoffs in July, memorizes the rooftop route, and keeps his
harness polished for a night that may never ask for him. The humor is
gentle, but the character underneath it is sincere, which is exactly the
register a Christmas naming contest rewards.

The name also does quiet structural work. "Almost" is a single ordinary
word, instantly memorable, and it turns every future mention into a small
joke with a heart: Almost is ready, Almost is waiting, Almost finally got
the call. A child can say it, a judge can remember it after reading a
hundred entries, and it needs no explanation beyond the sentence that
introduces it. The because-clause supplies the backstory, the name
supplies the punchline, and the final clause supplies the warmth.

There is a second, subtler reading as well. "Almost" is what the whole
backup role is: almost famous, almost needed, almost flying. Naming him
that is honest rather than grandiose, and the honesty is the charm. Santa
does not need a tenth legend; he needs a dependable deer who will be
ready at midnight if a hoof slips on the ice. Almost is that deer, and
the line lets the reader root for him in a single breath.

Design of this program
----------------------
The contest asks for exactly one line, so this program does exactly one
thing, deterministically, with no input, no randomness, no network access,
and no third-party dependencies — only the Python standard library.

* The entry text is a module-level constant, fixed at authoring time.
* Before anything is written, the entry is validated:
    - it must be a single line (no newline or carriage-return characters),
    - it must not carry leading or trailing whitespace,
    - it must be non-empty, and
    - it must fit within the contest limit of 160 characters
      (the entry is 107 characters, comfortably inside the limit).
* The validated entry is written to ``/output/entry.txt`` as UTF-8 with
  no trailing newline, so the file content is byte-for-byte the entry.
* The output directory is created if it does not already exist.
* A short confirmation line is printed to stdout reporting the character
  count, which makes manual runs easy to sanity-check without opening
  the output file.

Because the text is constant and validation is pure, every run produces
identical output on every machine. If the constant were ever edited into
an invalid state — too long, split across lines, or padded with spaces —
the program would fail loudly with a ``ValueError`` instead of silently
writing a non-conforming entry.
"""

from pathlib import Path

# The contest entry: one line, 107 characters, limit 160.
ENTRY = (
    "Santa's backup is named Almost, because he nearly made the team "
    "every year and trained like he already had."
)

# Contest constraint: the entry must fit within 160 characters.
MAX_LENGTH = 160

# Required output location for the entry file.
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it satisfies the contest rules.

    Raises:
        ValueError: if the entry is empty, spans multiple lines, has
            leading or trailing whitespace, or exceeds the character
            limit.
    """
    if not entry:
        raise ValueError("Entry must not be empty.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line.")
    if entry != entry.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"Entry is {len(entry)} characters; limit is {MAX_LENGTH}."
        )
    return entry


def main() -> None:
    """Validate the entry and write it to /output/entry.txt.

    The file is written as UTF-8 with no trailing newline, so its exact
    contents are the entry text and nothing else.
    """
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes directly so no platform newline translation can alter
    # the entry; the file stays byte-for-byte identical on every run.
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))
    print(f"Wrote {len(entry)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
