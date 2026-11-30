import hashlib

from datetime import date, datetime, time


def calculate_file_hash(file) -> str:
    sha256 = hashlib.sha256()

    for chunk in file.chunks():
        sha256.update(chunk)

    file.seek(0)

    return sha256.hexdigest()


def normalize_date(value: date | datetime | str) -> datetime:
    if isinstance(value, datetime):
        return value

    if isinstance(value, date):
        return datetime.combine(value, time.min)

    if isinstance(value, str):
        for date_format in ("%Y-%m-%d", "%d.%m.%Y"):
            try:
                return datetime.strptime(
                    value.strip(),
                    date_format,
                )
            except ValueError:
                continue

    raise ValueError(f"Некорректная дата заказа: {value!r}")
