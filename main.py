"""Entry for make.fun bounty: Houseplant's One-Line Complaint: Comedy Sprint.

Writes the houseplant's text message to /output/entry.txt.
"""

import os
from pathlib import Path

TEXT = (
    "Seven days dry and you finally visit? "
    "I'm not wilting, "
    "I'm doing a dramatic exit."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
