"""List the task inputs published alongside the AIDA architecture."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "data" / "examples"


def main():
    samples = sorted(ROOT.rglob("*.json"))
    if not samples:
        raise SystemExit("No example JSON files found.")
    for path in samples:
        item = json.loads(path.read_text(encoding="utf-8"))
        print(f"{item['case_id']}: {item.get('title', '(untitled)')}")
    print(f"\n{len(samples)} example inputs")


if __name__ == "__main__":
    main()
