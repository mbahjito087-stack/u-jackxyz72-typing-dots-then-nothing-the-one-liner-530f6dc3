"""Write a one-liner about typing dots that vanish."""

import os

LINE = (
    "I fixed my hair in bed and sat up straight for your typing dots, "
    "then you vanished — I was dressed up for a notification that never came."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
