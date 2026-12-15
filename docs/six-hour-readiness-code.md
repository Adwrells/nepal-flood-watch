# Six-hour neural network readiness

The existing model evaluation API now reports how many stored gauge readings
can be paired with a reading roughly six hours later. Damped Holt continues
to produce live forecasts and Persistence remains the evaluation baseline.

Each starting observation is matched to the nearest valid reading from the
same gauge within 15 minutes of the six-hour target. A pair is counted as
rising when the target level is above the starting level. These counts
describe the stored history. Nearby starting readings can share a target, so
the counts do not represent independent training examples.

## Pairing code

The following is the implementation in `backend/app/models/readiness.py`.

```python
"""Count timestamped targets for a future six-hour forecasting experiment."""
from bisect import bisect_left
from datetime import datetime, timedelta

from ..clean import NPT

HORIZON = timedelta(hours=6)
TOLERANCE = timedelta(minutes=15)


def six_hour_readiness(readings_by_station: dict) -> dict:
    """Match each reading to its closest six-hour target at the same gauge."""
    pairs = rising_pairs = gauges = 0
    for readings in readings_by_station.values():
        observations = {}
        for timestamp, level in readings:
            if level is None:
                continue
            try:
                seen = datetime.fromisoformat(timestamp)
            except (TypeError, ValueError):
                continue
            observations[seen if seen.tzinfo else seen.replace(tzinfo=NPT)] = level

        times = sorted(observations)
        matched = False
        for start in times:
            target = start + HORIZON
            index = bisect_left(times, target)
            candidates = times[max(0, index - 1):index + 1]
            end = min(candidates, key=lambda candidate: abs(candidate - target))
            if abs(end - target) > TOLERANCE:
                continue
            pairs += 1
            rising_pairs += observations[end] > observations[start]
            matched = True
        gauges += matched

    return {
        "horizon_hours": 6,
        "tolerance_minutes": 15,
        "pairs": pairs,
        "rising_pairs": rising_pairs,
        "gauges": gauges,
    }
```

## API integration

`GET /api/models/bakeoff` returns the counts in `six_hour_readiness`. The
existing model comparison still uses its original level series.

```python
readings, rain, danger = _training_data()
series = {sid: [level for _, level in rows] for sid, rows in readings.items()}
result = models.evaluate_all(series, rain, danger)
result["six_hour_readiness"] = six_hour_readiness(readings)
```
