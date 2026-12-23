# === Stage 1: Каркас модуля ===
# Project: DroneFlights
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import List


@dataclass
class Flight:
    location: str
    duration: int
    altitude: float
    date: date

    def summary(self) -> str:
        return (
            f"{self.location}: {self.duration} мин, "
            f"{self.altitude} м, {self.date.isoformat()}"
        )


def demo_flights() -> List[Flight]:
    return [
        Flight("Парк Горького", 15, 120.0, date(2025, 1, 15)),
        Flight("Зелёный город", 20, 90.0, date(2025, 1, 16)),
        Flight("Центральный парк", 30, 150.0, date(2025, 1, 17)),
    ]


def main() -> None:
    flights = demo_flights()
    print("Журнал полётов дрона DroneFlights")
    print("-" * 40)
    for index, flight in enumerate(flights, start=1):
        print(f"{index}. {flight.summary()}")


if __name__ == "__main__":
    main()
