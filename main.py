"""Your Cat's Name and Why entry for make.fun.

Running this program writes my cat's name, and why it is called
that, in one line into /output/entry.txt.
"""

import os

TEXT = "My cat is named Ctrl+Z, because the moment after he knocks a full glass off the table and stares at me, I desperately wish I could undo him."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
