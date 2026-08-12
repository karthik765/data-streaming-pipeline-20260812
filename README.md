# Streaming Data Pipeline

Event-driven streaming pipeline with a producer that emits click events and a consumer that windows, aggregates, and outputs per-minute metrics — the core pattern behind Kafka-style systems.

## Structure

- `main.py` - Demo: push events through a windowed aggregator.
- `pipeline.py` - Simulated streaming pipeline (producer -> windowed aggregator).
- `test_pipeline.py` - Unit tests for the streaming pipeline.

## Run

```bash
python main.py
```

## Tests

```bash
python -m unittest discover
```

No external dependencies required.
