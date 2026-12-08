#!/usr/bin/env python3
from pathlib import Path
import os

# ponytail: one static sentence; no generator needed
LINE = "A stranger you will never meet again held the elevator for you yesterday, and because you actually said thank you, they have been walking a little lighter all week."

def main() -> None:
    target = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
