"""Write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Don't tell Marcus the ladder fell 20 minutes ago "
    "and I'm still on the roof. "
    "Wait. Marcus, bring the ladder. -Dad"
)


def write_line():
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(write_line() + "\n")


if __name__ == "__main__":
    main()
