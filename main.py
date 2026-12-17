"""Write one short, polite apology line to /output/entry.txt."""

import os

LINE = (
    "Please forgive me: I came to dust one table and somehow emptied the "
    "whole house — production is deleted, entirely my fault, and I'll stay, "
    "make tea, and help carry everything back in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
