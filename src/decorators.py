import functools
from pathlib import Path
from typing import Any, Callable

file_operations = Path(__file__).parent.parent / "reports" / "reports.json"


def write_report(filename: str = file_operations):
    """
    Декоратор для записи отчетов
    :param filename: файл для записи (по умолчанию - reports/reports.json
    :return: записывает отчет
    """

    def decorator(function: Callable) -> Callable:
        @functools.wraps(function)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            result = function(*args, **kwargs)
            with open(filename, "a", encoding="utf-8"):
                result.to_json(filename, orient="records", force_ascii=False, indent=4)
                return result

        return wrapper

    return decorator
