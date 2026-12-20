"""Write one line from a houseplant that has quietly given up."""

import os


LINE = (
    "Save the apology watering; I've made peace with this windowsill "
    "and written my will in brown tips."
)


def main() -> None:
    """Write the entry to /output/entry.txt and print it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
