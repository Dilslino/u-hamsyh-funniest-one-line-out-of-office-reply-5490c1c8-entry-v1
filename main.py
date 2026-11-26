"""Write one one-line out-of-office reply to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. No network. Deterministic: the same bytes every run.

The line: the sender is out of office recharging their will to live,
and the reader's email has been filed under "brave of you to assume
I'll reply". Reads like a real auto-reply, with the joke in the filing
system. The first half states the absence; the second half quietly
tells the sender their email is already lost in a folder named after
their optimism. Deadpan, specific, no padding.
"""

import os
import sys

LINE = (
    "I'm out of office, recharging my will to live. Your email has "
    "been filed under 'brave of you to assume I'll reply.'"
)

MAX_CHARS = 160


def checked_line_bytes() -> bytes:
    """Encode the line and enforce the competition gate before writing.

    The entry must be valid UTF-8, hold 1 to 160 Unicode code points,
    contain at least one non-whitespace character, and be a single line.
    Anything outside the gate is a hard failure, never a silent bad file.
    """
    if not any(char for char in LINE if not char.isspace()):
        print("error: line is only whitespace", file=sys.stderr)
        sys.exit(1)
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if len(LINE) > MAX_CHARS:
        print(
            f"error: entry is {len(LINE)} chars, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        sys.exit(1)
    try:
        return LINE.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry is not valid UTF-8: {exc}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    data = checked_line_bytes()
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
