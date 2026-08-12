"""Simulated streaming pipeline (producer -> windowed aggregator)."""
import random
from collections import deque
from datetime import datetime, timedelta, timezone

random.seed(5)

def produce():
    while True:
        yield {
            "ts": datetime.now(timezone.utc).replace(tzinfo=None),
            "user": f"u{random.randrange(100)}",
            "page": random.choice(["/home", "/shop", "/cart", "/checkout"]),
            "value": random.choice([1, 1, 1, 2, 5]),
        }

class WindowedAggregator:
    def __init__(self, window_sec=5):
        self.buf = deque()
        self.window = window_sec

    def push(self, event):
        now = event["ts"]
        self.buf.append(event)
        while self.buf and now - self.buf[0]["ts"] > timedelta(seconds=self.window):
            self.buf.popleft()
        return self.report()

    def report(self):
        agg = {}
        for e in self.buf:
            agg[e["page"]] = agg.get(e["page"], 0) + e["value"]
        return dict(sorted(agg.items()))
