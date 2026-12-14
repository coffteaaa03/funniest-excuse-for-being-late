"""Write the one-line excuse entry to /output/entry.txt."""

import os

ENTRY = "Sorry, the 8:03 bus driver stopped for 14 minutes to buy lottery tickets, lost, and made all 31 of us applaud his optimism before he would open the doors at my stop."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
