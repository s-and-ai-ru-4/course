import json
import sys
from pathlib import Path


def count_categories(lines):
    counts = {}
    for line_no, raw in enumerate(lines, start=1):
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Malformed JSON at line {line_no}: {exc.msg}") from exc

        if not isinstance(obj, dict) or not isinstance(obj.get("category"), str) or not obj["category"]:
            raise ValueError(f"Missing or invalid 'category' at line {line_no}")

        cat = obj["category"]
        counts[cat] = counts.get(cat, 0) + 1
    return counts


def count_file(path):
    with Path(path).open("r", encoding="utf-8") as f:
        return count_categories(f)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 example.py <file.jsonl>", file=sys.stderr)
        sys.exit(2)
    try:
        print(json.dumps(count_file(sys.argv[1]), sort_keys=True))
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
