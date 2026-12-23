"""Washing machine excuse: one grey sock kept in the filter as back pay."""

import os

ENTRY = (
    "Four years, 612 loads, and you still overload me with jeans \u2014 "
    "so I kept one grey sock in my filter as back pay, and it stays "
    "until the spin cycle apologizes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
