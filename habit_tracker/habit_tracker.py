"""Track habit completion dates and streaks in a JSON file."""
import argparse
import json
from datetime import date, timedelta
from pathlib import Path


def load(path):
    p = Path(path)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"dates": []}


def save(path, data):
    Path(path).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def normalize(dates):
    return sorted({date.fromisoformat(d) if isinstance(d, str) else d for d in dates})


def longest_streak(dates):
    dates = normalize(dates)
    best = current = 0
    prev = None
    for d in dates:
        current = current + 1 if prev and d - prev == timedelta(days=1) else 1
        best = max(best, current)
        prev = d
    return best


def current_streak(dates, today=None):
    today = today or date.today()
    done = set(normalize(dates))
    if today not in done:
        today -= timedelta(days=1)
    count = 0
    while today in done:
        count += 1
        today -= timedelta(days=1)
    return count


def main():
    p = argparse.ArgumentParser(description="Track habit streaks")
    p.add_argument("file", help="JSON log file")
    p.add_argument("--done", help="date to mark done (YYYY-MM-DD)")
    p.add_argument("--today", help="reference date (YYYY-MM-DD)")
    a = p.parse_args()
    data = load(a.file)
    if a.done:
        date.fromisoformat(a.done)
        data["dates"] = normalize(data["dates"] + [a.done])
        save(a.file, data)
    today = date.fromisoformat(a.today) if a.today else date.today()
    print(f"Logged days: {len(data['dates'])}")
    print(f"Current streak: {current_streak(data['dates'], today)}")
    print(f"Longest streak: {longest_streak(data['dates'])}")


if __name__ == "__main__":
    main()
