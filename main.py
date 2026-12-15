"""Entry for make.fun bounty u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.

Writes the one-liner entry to entry.txt in the output directory.
"""
import os
from pathlib import Path

ENTRY = 'Deploying on Friday is buying a weekend ticket to production: front-row alerts, no refunds, rollback sold separately.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
