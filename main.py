"""Write the tiny-holiday entry to /output/entry.txt.

Deterministic, offline, standard library only.
"""

import os

ENTRY = (
    "Borrowed Minute Day: take 60 seconds from tomorrow's alarm "
    "and spend them at a window; tomorrow will never know it was robbed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
