"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "Stayin' Alive: two years in headphones on night buses I kept its 103 "
    "beats; when Dad collapsed I pushed to it, and he stayed alive."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
