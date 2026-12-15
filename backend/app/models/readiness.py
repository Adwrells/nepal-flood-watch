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
