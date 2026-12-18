import csv
from typing import List
from open_channel.core.hydraulics import SweepRow

class Exporter:
    @staticmethod
    def export_csv(filepath: str, rows: List[SweepRow]) -> None:
        with open(filepath, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Water Depth (m)", "Discharge (m3/s)", "Velocity (m/s)", "Froude Number"])
            for row in rows:
                writer.writerow([
                    f"{row.depth:.4f}",
                    f"{row.discharge:.4f}",
                    f"{row.velocity:.4f}",
                    f"{row.froude:.4f}"
                ])
