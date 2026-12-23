"""Empty Mug, 3 PM: writes one text message to /output/entry.txt."""

import os
import sys

TEXT = (
    "hey, it's your mug. 3pm, still empty, handle up like I'm hailing "
    "a taxi to the kettle. Coffee refill? I wasn't made to hold air "
    "and judgment."
)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args:
        if args in (["-h"], ["--help"]):
            print("Usage: python3 main.py  # writes the mug text to /output/entry.txt")
            return 0
        print("Usage: python3 main.py", file=sys.stderr)
        return 2

    # Guard the bounty gate locally: one text, 1-160 characters.
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        # Local fallback when /output is not writable outside the grader.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)

    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
