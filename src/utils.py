import json
import logging
import os
import time
from datetime import datetime
from pathlib import Path

import pandas as pd
import requests
from dotenv import load_dotenv

file_operations = Path(__file__).parent.parent / "data" / "operations.xlsx"
test_operations = Path(__file__).parent.parent / "data" / "test_operations.xlsx"
file_operations_json = Path(__file__).parent.parent / "data" / "user_settings.json"
log_file = Path(__file__).parent.parent / "logs" / "utils_logger.log"

logging.basicConfig(
    level=logging.DEBUG,
    encoding="utf-8",
    format="%(asctime)s - %(name)s - %(funcName)s - %(levelname)s - %(message)s",
    filename=log_file,  # Запись логов в файл
    filemode="w",
)

utils_logger = logging.getLogger("utils_logger")


def greating():
    """
    Функция выдает приветствие пользователю в зависисмости от времени
    :return: Возвращает приветствие
    """
    now_time = int(datetime.now().strftime("%H"))
    if 6 <= now_time < 12:
        utils_logger.info("Функция успешно отработала")
        return "Доброе утро"
    elif 12 <= now_time < 18:
        utils_logger.info("Функция успешно отработала")
        return "Добрый день"
    elif 18 <= now_time < 24:
        utils_logger.info("Функция успешно отработала")
        return "Добрый вечер"
    else:
        utils_logger.info("Функция успешно отработала")
        return "Доброй ночи"


def get_card_consumption(end_date: str):
    """
    Функция получает информацию по карте
    :param end_date: конечноая дата поиска (1 месяц)
    :return: возврщает информацию о карте, траты и кэшбэк
    """
    if not isinstance(end_date, str):
        utils_logger.error(
            "Файл должен быть указан в формате строки! " "Будет использовано значение по умолчанию: 31.01.2018"
        )
        end_date = "31.01.2018"
    try:
        datetime.strptime(end_date, "%d.%m.%Y")
    except ValueError:
        utils_logger.error(
            "Файл должен быть указан в формате ДД.ММ.ГГГГ! " "Будет использовано значение по умолчанию: 31.01.2018"
        )
        end_date = "31.01.2018"
    start_date = f"01{end_date[2:]}"
    format_string = "%d.%m.%Y"
    date_object_start = datetime.strptime(start_date, format_string)
    date_object_end = datetime.strptime(end_date, format_string)
    data_operations = pd.read_excel(file_operations)
    data_operations["Дата операции"] = pd.to_datetime(data_operations["Дата операции"], dayfirst=True)
    date_sort = data_operations[data_operations["Дата операции"].between(date_object_start, date_object_end)]
    result = date_sort.loc[:, ["Статус", "Номер карты", "Сумма платежа"]]
    sort_data_operations = result[result["Статус"] != "FAILED"].groupby("Номер карты")["Сумма платежа"].sum().abs()
    card_consumption = []
    for card_number, card_spending in sort_data_operations.items():
        new_dict = {
            "last_digits": card_number[1:],
            "total_spent": round(card_spending, 2),
            "cashback": round(card_spending * 0.01, 2),
        }
        card_consumption.append(new_dict)
    utils_logger.info("Функция успешно отработала")
    return card_consumption


def get_top_transactions(end_date: str):
    """
    Функция выводит топ 5 транзакций за время (1 месяц)
    :param end_date: последняя дата месяца
    :return: возвращает топ 5 трат за месяц
    """
    if not isinstance(end_date, str):
        utils_logger.error(
            "Файл должен быть указан в формате строки! " "Будет использовано значение по умолчанию: 31.01.2018"
        )
        end_date = "31.01.2018"
    try:
        datetime.strptime(end_date, "%d.%m.%Y")
    except ValueError:
        utils_logger.error(
            "Файл должен быть указан в формате ДД.ММ.ГГГГ! " "Будет использовано значение по умолчанию: 31.01.2018"
        )
        end_date = "31.01.2018"
    start_date = f"01{end_date[2:]}"
    format_string = "%d.%m.%Y"
    date_object_start = datetime.strptime(start_date, format_string)
    date_object_end = datetime.strptime(end_date, format_string)
    data_operations = pd.read_excel(file_operations)
    data_operations["Дата операции"] = pd.to_datetime(data_operations["Дата операции"], dayfirst=True)
    date_sort = data_operations[data_operations["Дата операции"].between(date_object_start, date_object_end)]
    result = date_sort.loc[:, ["Дата платежа", "Статус", "Номер карты", "Сумма платежа", "Категория", "Описание"]]
    sort_data_operations = result[result["Статус"] != "FAILED"].sort_values(by="Сумма платежа", ascending=True).head(5)
    top_transactions = []
    for index, row in sort_data_operations.iterrows():
        new_dict = {
            "date": row["Дата платежа"],
            "amount": row["Сумма платежа"] * -1,
            "category": row["Категория"],
            "description": row["Описание"],
        }
        top_transactions.append(new_dict)
    utils_logger.info("Функция успешно отработала")
    return top_transactions


def get_currency_rates():
    """
    Функция возвращает курс валют
    :return: возвращение курса валют и их цены
    """
    with open(file_operations_json, "r", encoding="utf-8") as f:
        data_operations = json.load(f)

    new_currency_list = []
    load_dotenv()
    API_KEY = os.getenv("API_KEY")

    for currency in data_operations["user_currencies"]:
        url = "https://www.alphavantage.co/query"
        payload = {
            "function": "CURRENCY_EXCHANGE_RATE",
            "from_currency": currency,
            "to_currency": "RUB",
            "apikey": API_KEY,
        }
        response = requests.get(url, params=payload)
        time.sleep(2)
        status_code = response.status_code
        result = response.json()
        if status_code == 200:
            new_dict = {"currency": currency, "rate": result["Realtime Currency Exchange Rate"]["5. Exchange Rate"]}
            new_currency_list.append(new_dict)
        else:
            print(f"Запрос не был успешным. Возможная причина: {response.reason}")

    utils_logger.info("Функция успешно отработала")
    return new_currency_list


def get_stocks_price():
    """
    Функция возвращает цену и список заданных акций
    :return: вовращает цену и список акций
    """
    with open(file_operations_json, "r", encoding="utf-8") as f:
        data_operations = json.load(f)

    new_stocks_list = []
    load_dotenv()
    API_KEY = os.getenv("API_KEY")

    for stocks in data_operations["user_stocks"]:
        url = "https://www.alphavantage.co/query"
        payload = {"function": "GLOBAL_QUOTE", "symbol": stocks, "apikey": API_KEY}
        response = requests.get(url, params=payload)
        time.sleep(2)
        status_code = response.status_code
        result = response.json()
        if status_code == 200:
            new_dict = {"stock": stocks, "price": result["Global Quote"]["05. price"]}
            new_stocks_list.append(new_dict)
        else:
            print(f"Запрос не был успешным. Возможная причина: {response.reason}")

    utils_logger.info("Функция успешно отработала")
    return new_stocks_list


def get_transactions(file: str):
    """
    Функция получает транзакции из файла
    :param file: файл для работы
    :return: Ворврпащает список транзакций
    """
    if not isinstance(file, str):
        utils_logger.error("Файл должен быть указан в формате строки!")
        raise ValueError("Файл должен быть указан в формате строки!")
    data_operations = pd.read_excel(file)
    return data_operations.to_dict("records")
