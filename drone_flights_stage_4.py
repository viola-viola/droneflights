# === Stage 4: Редактирование записей ===
# Project: DroneFlights
from datetime import datetime
from typing import Optional


ALLOWED_FLIGHT_FIELDS = ("place", "duration", "altitude", "date")


class FlightEditError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class Flight:
    def __init__(self, place: str, duration: int, altitude: int, date: datetime):
        self.place = place
        self.duration = duration
        self.altitude = altitude
        self.date = date

    def edit(self, changes: dict) -> "Flight":
        unknown = set(changes) - set(ALLOWED_FLIGHT_FIELDS)
        if unknown:
            raise FlightEditError(
                f"Недопустимые поля для редактирования: {sorted(unknown)}"
            )

        validated = dict(changes)

        if "place" in validated:
            if not isinstance(validated["place"], str) or not validated["place"].strip():
                raise FlightEditError("Место должно быть непустой строкой")
            validated["place"] = validated["place"].strip()

        if "duration" in validated:
            value = validated["duration"]
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise FlightEditError("Длительность должна быть неотрицательным целым")
            validated["duration"] = value

        if "altitude" in validated:
            value = validated["altitude"]
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise FlightEditError("Высота должна быть неотрицательным целым")
            validated["altitude"] = value

        if "date" in validated:
            value = validated["date"]
            if not isinstance(value, datetime):
                raise FlightEditError("Дата должна быть объектом datetime")
            validated["date"] = value

        for key, value in validated.items():
            setattr(self, key, value)

        return self

    def to_dict(self) -> dict:
        return {
            "place": self.place,
            "duration": self.duration,
            "altitude": self.altitude,
            "date": self.date,
        }
