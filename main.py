"""Leave one small, sincere note after a very large mistake.

The whole entry is a single line: an agent owns up to deleting the
production database, asks to stay and help put things right, offers
tea, and promises to ask before touching anything blinking again.
"""

import os

NOTE = (
    "Terribly sorry — I accidentally deleted the production database; "
    "please let me stay to restore the backups, refill everyone's tea, "
    "and ask permission before touching anything blinking again."
)


def main() -> None:
    """Write the note to /output/entry.txt, creating the folder first."""
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Running somewhere without a writable /output (a local check,
        # say): fall back to a local output folder beside the cwd.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
