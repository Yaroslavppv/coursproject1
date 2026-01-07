import logging
import math
from datetime import datetime
from pathlib import Path

file_operations = Path(__file__).parent.parent / "data" / "operations.xlsx"
log_file = Path(__file__).parent.parent / "logs" / "services_logger.log"

logging.basicConfig(
    level=logging.DEBUG,
    encoding="utf-8",
    format="%(asctime)s - %(name)s - %(funcName)s - %(levelname)s - %(message)s",
    filename=log_file,  # Запись логов в файл
    filemode="w",
)

services_logger = logging.getLogger("services_logger")


def investment_bank(month: str, transactions: list[dict[str, any]], limit: int) -> float:
    """
    Функция инвесткопилки
    :param month: месяц
    :param transactions: список транзакций
    :param limit: лимит для инвесткопилки (10,50,100)
    :return: возвращает итоговую сумму накопления
    """
    try:
        date = datetime.strptime(month, "%Y-%m")
    except ValueError:
        services_logger.error(
            "Месяц должен быть указан в формате ГГГГ-ММ! " "Будет использовано значение по умолчанию: 2018-01"
        )
        date = datetime(2018, 1, 1)
    if limit not in [10, 50, 100]:
        services_logger.error("Возможно округление только до 10, 50 или 100. По умолчанию будет использовано: 10 ")
        limit = 10
    total_ceil_sum = 0
    for el in transactions:
        if el["Статус"] == "OK":
            date_operations = datetime.strptime(str(el["Дата операции"]), "%d.%m.%Y %H:%M:%S")
            if date_operations.month == date.month and date_operations.year == date.year:
                if el["Сумма операции"] < 0:
                    result = math.ceil((el["Сумма операции"] * -1) / limit) * limit
                    total_ceil_sum += result - (el["Сумма операции"] * -1)

    services_logger.info("Функция успешно отработала")
    return round(total_ceil_sum, 2)
