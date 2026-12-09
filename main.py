"""Late excuse: the alarm won the disagreement by snoozing first (1-140 chars)."""
import os

ENTRY = "Sorry I'm late; my alarm and I had a disagreement, and it won by snoozing first."
LIMIT = 140
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)


def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
