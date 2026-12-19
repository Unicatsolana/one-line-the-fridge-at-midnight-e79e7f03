import os

LINE = (
    "Opening the fridge at midnight, I sniff the leftovers "
    "like a detective who wants the suspect to be innocent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
