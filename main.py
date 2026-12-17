# SPDX-License-Identifier: MIT
"""Write a house cat's one-line formal resignation letter."""

import os

ENTRY = (
    "Dear human, I hereby resign as your unpaid 6 a.m. alarm, lap warmer, "
    "and litter-box inspector; promote the houseplant—it never asks for dinner."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
