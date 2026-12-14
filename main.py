"""Name a Tiny Holiday for Today — one tiny invented holiday, <=140 chars."""

import os

HOLIDAY = (
    "Pocket Treasure Day: Search a forgotten pocket, crown the find—coin, "
    "receipt, heroic lint—and thank yesterday-you for hiding it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY)


if __name__ == "__main__":
    main()
