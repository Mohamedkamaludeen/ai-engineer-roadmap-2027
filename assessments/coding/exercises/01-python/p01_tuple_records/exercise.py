"""Tuple records and summaries (task 01.p01)

The problem is described in assessments/coding/01-python.md
"""
def summarise(readings):
    """Map sensor_id -> (count, average_temperature, max_humidity)."""
    raise NotImplementedError


if __name__ == "__main__":
    readings = [("s1", 21.0, 45.0), ("s2", 19.5, 60.0), ("s1", 22.5, 41.0), ("s2", 18.0, 63.5)]
    for sensor, stats in summarise(readings).items():
        print(sensor, stats)
