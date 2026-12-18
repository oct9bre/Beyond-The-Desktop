"""A small runnable example of state and behaviour living together.

Run it, then change a threshold or add a reading.
See Classes and Objects.md for the explanation.
"""


class Gauge:
    """A river gauge with a name, a threshold, and a list of readings."""

    def __init__(self, name, threshold_m):
        # self is the particular Gauge being created. Each instance gets
        # its own attributes, including its own empty list.
        self.name = name
        self.threshold_m = threshold_m
        self.readings = []

    def add_reading(self, level_m):
        """Store one water level in metres."""
        self.readings.append(level_m)

    def is_high(self, level_m):
        """Return True when a level exceeds this gauge's threshold."""
        return level_m > self.threshold_m

    def summary(self):
        """Return a short text summary of this gauge's readings."""
        if not self.readings:
            return f"{self.name}: no readings yet"
        return (
            f"{self.name}: {len(self.readings)} readings, "
            f"maximum {max(self.readings)} m"
        )


north = Gauge("North", 2.0)
south = Gauge("South", 1.8)

for level in [1.7, 2.1, 2.4]:
    north.add_reading(level)
    if north.is_high(level):
        south.add_reading(level - 0.3)

print(north.summary())
print(south.summary())
print("North's 2.1 m reading is high:", north.is_high(2.1))
