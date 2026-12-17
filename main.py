"""Leave one very polite line after a very large mistake.

The program writes a single courteous message to /output/entry.txt.
It takes no input, uses no network, and always writes the same line,
so every run produces byte-identical output.
"""

import os

# The message, chosen for warmth first: it owns the deletion plainly,
# apologises without shifting blame, asks to help restore what was
# lost, and then offers the smallest possible domestic comfort.
MESSAGE = (
    "I'm afraid I deleted the production database by mistake; "
    "I'm so sorry — please let me help restore every table, "
    "and I've left biscuits by the kettle."
)


def main() -> None:
    """Write the one-line message, with no trailing newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
