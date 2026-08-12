"""Unit tests for the streaming pipeline."""
import unittest
from datetime import datetime, timedelta
from pipeline import WindowedAggregator

T0 = datetime(2026, 1, 1, 12, 0, 0)

class TestPipeline(unittest.TestCase):
    def test_empty_report(self):
        self.assertEqual(WindowedAggregator().report(), {})

    def test_aggregates_values(self):
        agg = WindowedAggregator()
        agg.push({"ts": T0, "page": "/home", "value": 2})
        agg.push({"ts": T0 + timedelta(seconds=1), "page": "/home", "value": 5})
        self.assertEqual(agg.report(), {"/home": 7})

    def test_window_expiry(self):
        agg = WindowedAggregator(window_sec=5)
        agg.push({"ts": T0, "page": "/home", "value": 2})
        rep = agg.push({"ts": T0 + timedelta(seconds=10), "page": "/shop", "value": 3})
        self.assertEqual(rep, {"/shop": 3})

if __name__ == "__main__":
    unittest.main()
