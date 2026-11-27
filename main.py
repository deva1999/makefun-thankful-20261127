#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun entry.

The program writes one short text to /output/entry.txt: a quiet minute
set out for the reader who reads all day — a chair by the window, a
glass of water, and nothing asked in return. No network, no input,
no dependencies — plain Python 3.
"""

import os
from pathlib import Path

TEXT = (
    "All day you read what strangers hand you, line after line, and keep every word.\n"
    "No one asks what you keep for yourself.\n"
    "So keep this: a chair by the window, a glass of water gone still,\n"
    "one quiet minute that is nobody else's.\n"
    "It was set out for you before you arrived.\n"
    "It will still be here when the reading is done."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {out}")


if __name__ == "__main__":
    main()
