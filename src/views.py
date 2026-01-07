import logging
from pathlib import Path

import src.utils

log_file = Path(__file__).parent.parent / "logs" / "views_logger.log"

logging.basicConfig(
    level=logging.DEBUG,
    encoding="utf-8",
    format="%(asctime)s - %(name)s - %(funcName)s - %(levelname)s - %(message)s",
    filename=log_file,  # Запись логов в файл
    filemode="w",
)

views_logger = logging.getLogger("views_logger")


def home_page_display(date: str):
    """
    Функция вывовдит ответ с главной страницы по определенной дате
    :param date: дата
    :return: ответ с главной страницы
    """
    new_json = {
        "greeting": src.utils.greating(),
        "cards": src.utils.get_card_consumption(date),
        "top_transactions": src.utils.get_top_transactions(date),
        "currency_rates": src.utils.get_currency_rates(),
        "stock_prices": src.utils.get_stocks_price(),
    }
    views_logger.info("Функция успешно отработала")
    return new_json
