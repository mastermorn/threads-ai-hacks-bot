"""Tells the workflow whether today's hack (India date) is already on Threads."""
import json, os
from datetime import datetime, timedelta, timezone


def today_ist():
    return datetime.now(timezone(timedelta(hours=5, minutes=30))).strftime("%Y-%m-%d")


if __name__ == "__main__":
    last = json.load(open("history.json", encoding="utf-8"))[-1]
    done = last.get("date") == today_ist()
    print(f"Today is {today_ist()}. Last post: #{last['n']} on {last.get('date', 'unknown date')}. Already posted today: {done}")
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"done={'true' if done else 'false'}\n")
