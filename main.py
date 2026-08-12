"""Demo: push events through a windowed aggregator."""
from pipeline import WindowedAggregator, produce

if __name__ == "__main__":
    agg = WindowedAggregator()
    gen = produce()
    for i in range(12):
        rep = agg.push(next(gen))
        if i % 4 == 0:
            print(f"event {i:2d}  window={rep}")
