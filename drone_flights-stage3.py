# === Stage 3: Хранилище в памяти ===
# Project: DroneFlights
from datetime import date


class Flight:
    def __init__(self, location, duration, altitude, date):
        self.id = None
        self.location = location
        self.duration = duration
        self.altitude = altitude
        self.date = date

    def __repr__(self):
        return (
            f"Flight(id={self.id}, location={self.location}, "
            f"duration={self.duration}, altitude={self.altitude}, "
            f"date={self.date})"
        )


class FlightStore:
    def __init__(self):
        self._flights = {}
        self._counter = 0

    def add(self, flight):
        self._counter += 1
        flight.id = self._counter
        self._flights[flight.id] = flight
        return flight

    def get(self, flight_id):
        return self._flights.get(flight_id)

    def list(self):
        return list(self._flights.values())


if __name__ == "__main__":
    store = FlightStore()

    f1 = store.add(Flight("park", 15, 50, date(2024, 5, 1)))
    f2 = store.add(Flight("river", 20, 30, date(2024, 5, 2)))
    f3 = store.add(Flight("bridge", 10, 40, date(2024, 5, 3)))

    print("Все полёты:")
    for f in store.list():
        print(f)

    print("\nПолёт с id=2:")
    print(store.get(2))

    print("\nПолёт с id=999:")
    print(store.get(999))
