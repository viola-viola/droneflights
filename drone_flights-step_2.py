# === Stage 2: Проверка полей ===
# Project: DroneFlights
from datetime import datetime


class FlightValidationError(Exception):
    pass


def normalize_flight_input(raw):
    if not isinstance(raw, dict):
        raise FlightValidationError("Введите данные в формате словаря: {'место': ..., 'длительность': ..., 'высота': ..., 'дата': ...}")
    if 'место' not in raw:
        raise FlightValidationError("Необходимо указать место вылета")
    if 'длительность' not in raw:
        raise FlightValidationError("Необходимо указать длительность полёта")
    if 'высота' not in raw:
        raise FlightValidationError("Необходимо указать высоту полёта")
    if 'дата' not in raw:
        raise FlightValidationError("Необходимо указать дату полёта")
    place = raw['место'].strip()
    if not place:
        raise FlightValidationError("Место вылета не может быть пустым")
    duration = _parse_duration(raw['длительность'])
    if duration is None:
        raise FlightValidationError("Длительность должна быть положительным числом (в минутах)")
    height = _parse_height(raw['высота'])
    if height is None:
        raise FlightValidationError("Высота должна быть неотрицательным числом (в метрах)")
    flight_date = _parse_date(raw['дата'])
    if flight_date is None:
        raise FlightValidationError("Дата должна быть в формате ГГГГ-ММ-ДД")
    return {'место': place, 'длительность': duration, 'высота': height, 'дата': flight_date}


def _parse_duration(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return value
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _parse_height(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return value
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    if not isinstance(value, str):
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return None


def validate_flight(raw):
    normalized = normalize_flight_input(raw)
    if normalized['длительность'] <= 0:
        raise FlightValidationError("Длительность полёта должна быть больше нуля")
    if normalized['высота'] < 0:
        raise FlightValidationError("Высота полёта не может быть отрицательной")
    if normalized['высота'] > 5000:
        raise FlightValidationError("Высота превышает максимальное ограничение в 5000 метров")
    return normalized
