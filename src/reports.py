import logging
from datetime import datetime
from pathlib import Path
from typing import Optional

import pandas as pd
from dateutil.relativedelta import relativedelta

import src.utils
from src.decorators import write_report

file_operations = Path(__file__).parent.parent / "data" / "operations.xlsx"
log_file = Path(__file__).parent.parent / "logs" / "reports_logger.log"

logging.basicConfig(
    level=logging.DEBUG,
    encoding="utf-8",
    format="%(asctime)s - %(name)s - %(funcName)s - %(levelname)s - %(message)s",
    filename=log_file,  # Запись логов в файл
    filemode="w",
)

reports_logger = logging.getLogger("reports_logger")


@write_report()
def spending_by_category(transactions: pd.DataFrame, category: str, date: Optional[str] = None) -> pd.DataFrame:
    """
    Функция возвращает траты по заданной категории за последние три месяца (от переданной даты).
    :param transactions: список транзакций
    :param category: категоря
    :param date: дата начала периода (3 месяца от нее)
    :return: возвращает траты по категории
    """
    try:
        date_operations_start = datetime.strptime(date, "%Y-%m")
    except ValueError:
        reports_logger.error(
            "Месяц должен быть указан в формате ГГГГ-ММ! " "Будет использовано значение по умолчанию: 2018-01"
        )
        date_operations_start = datetime.now()
    if not isinstance(category, str):
        reports_logger.error("Категоря должна бысть указана строкой")
        raise ValueError("Категоря должна бысть указана строкой")
    new_list = []
    date_operations_end = date_operations_start - relativedelta(months=3)
    for el in transactions:
        if el["Статус"] == "OK":
            date_operations = datetime.strptime(str(el["Дата операции"]), "%d.%m.%Y %H:%M:%S")
            if date_operations_end < date_operations < date_operations_start:
                if el["Категория"] == category:
                    new_list.append(el)
    df = pd.DataFrame(new_list)
    reports_logger.info("Функция успешно отработала")
    return df


if __name__ == "__main__":
    print(spending_by_category(src.utils.get_transactions(str(file_operations)), "Супермаркеты", "2019-01"))
