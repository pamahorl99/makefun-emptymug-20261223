"""Empty Mug, 3 PM: writes one text message to /output/entry.txt."""

import os

TEXT = (
    "hey, it's your mug. 3pm, still empty, handle up like I'm hailing "
    "a taxi to the kettle. Coffee refill? I wasn't made to hold air "
    "and judgment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
