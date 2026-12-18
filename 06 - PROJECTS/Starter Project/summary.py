"""A small rainfall summary tool.

This is a working starting point, not a finished project.
Run it, read it, then extend it as described in README.md.
"""


def summarize(values, threshold):
    """Return simple statistics for a list of rainfall readings in mm."""
    return {
        "count": len(values),
        "total": sum(values),
        "mean": sum(values) / len(values),
        "maximum": max(values),
        "above": sum(1 for value in values if value > threshold),
    }


def report(values, threshold):
    """Build a readable text report from a list of readings."""
    stats = summarize(values, threshold)
    lines = [
        f"Readings: {stats['count']}",
        f"Total: {stats['total']} mm",
        f"Mean: {stats['mean']:.1f} mm",
        f"Maximum: {stats['maximum']} mm",
        f"Days above {threshold} mm: {stats['above']}",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    # Hard-coded data keeps the first version easy to understand.
    # Reading a file is one of the extensions in README.md.
    daily_mm = [12, 18, 5, 0, 23, 7]
    print(report(daily_mm, threshold=10))
