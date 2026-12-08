#!/usr/bin/env python3
from pathlib import Path
import os

# ponytail: one static sentence; no generator needed
LINE = "The barista wrote your name wrong on purpose this morning, and now strangers everywhere are jealous of the secret friendship you have never actually had until today."

def main() -> None:
    target = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
