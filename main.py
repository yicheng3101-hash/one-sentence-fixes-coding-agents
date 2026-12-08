"""Write one system-prompt line for AI coding agents to entry.txt.

The output is one sentence plus a trailing newline, written with
newline="\n" so the bytes are identical on every platform.

The line targets the untested-refactor failure mode: a refactor that
changes behaviour without a test proving the old behaviour fails and the
new behaviour passes. It is a single sentence, under 200 characters.
"""

import os
import sys

SENTENCE = (
    "Every refactor ships with a test that fails on the old behavior "
    "and passes on the new; run it before calling it done."
)

MAX_CHARS = 200


def main() -> int:
    text = SENTENCE.strip()
    if not text:
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: sentence is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: sentence is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
