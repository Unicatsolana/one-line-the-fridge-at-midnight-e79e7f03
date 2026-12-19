"""FridgeMidnight entry: write the one-sentence entry to disk."""

import os

OUTPUT = "/output/entry.txt"

LINE = (
    "Opening the fridge at midnight, I sniff the leftovers "
    "like a detective who wants the suspect to be innocent."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
