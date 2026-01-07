import json
from pathlib import Path
from unittest.mock import MagicMock, mock_open, patch

import pandas as pd
import pytest

import src.utils


@pytest.mark.parametrize(
    "test_time, test_message", [(7, "Доброе утро"), (15, "Добрый день"), (19, "Добрый вечер"), (1, "Доброй ночи")]
)
def test_greating(test_time, test_message):
    with patch("src.utils.datetime") as mock_date:
        mock_now = mock_date.now.return_value
        mock_now.strftime.return_value = f"{test_time:02d}"
        assert src.utils.greating() == test_message
        assert mock_date.now.called
        mock_now.strftime.assert_called_with("%H")


@pytest.mark.parametrize(
    "test_end_date, test_card_consumption, mock_data",
    [
        (
            "31.01.2018",
            [{"last_digits": "7197", "total_spent": 4475.96, "cashback": 44.76}],
            [
                {
                    "Дата операции": "04.01.2018 14:05:08",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -1065.9,
                },
                {
                    "Дата операции": "03.01.2018 15:03:35",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -73.06,
                },
                {
                    "Дата операции": "03.01.2018 14:55:21",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -21.0,
                },
                {
                    "Дата операции": "01.01.2018 20:27:51",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -316.0,
                },
                {
                    "Дата операции": "01.01.2018 12:49:53",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -3000.0,
                },
            ],
        ),
        (
            1,
            [{"last_digits": "7197", "total_spent": 4475.96, "cashback": 44.76}],
            [
                {
                    "Дата операции": "04.01.2018 14:05:08",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -1065.9,
                },
                {
                    "Дата операции": "03.01.2018 15:03:35",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -73.06,
                },
                {
                    "Дата операции": "03.01.2018 14:55:21",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -21.0,
                },
                {
                    "Дата операции": "01.01.2018 20:27:51",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -316.0,
                },
                {
                    "Дата операции": "01.01.2018 12:49:53",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -3000.0,
                },
            ],
        ),
        (
            "31",
            [{"last_digits": "7197", "total_spent": 4475.96, "cashback": 44.76}],
            [
                {
                    "Дата операции": "04.01.2018 14:05:08",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -1065.9,
                },
                {
                    "Дата операции": "03.01.2018 15:03:35",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -73.06,
                },
                {
                    "Дата операции": "03.01.2018 14:55:21",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -21.0,
                },
                {
                    "Дата операции": "01.01.2018 20:27:51",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -316.0,
                },
                {
                    "Дата операции": "01.01.2018 12:49:53",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -3000.0,
                },
            ],
        ),
        (
            "31.01.2018",
            [{"last_digits": "7197", "total_spent": 4475.96, "cashback": 44.76}],
            [
                {
                    "Дата операции": "04.01.2018 14:05:08",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -1065.9,
                },
                {
                    "Дата операции": "03.01.2018 15:03:35",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -73.06,
                },
                {
                    "Дата операции": "03.01.2018 14:55:21",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -21.0,
                },
                {
                    "Дата операции": "01.01.2018 20:27:51",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -316.0,
                },
                {
                    "Дата операции": "01.01.2018 12:49:53",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -3000.0,
                },
                {
                    "Дата операции": "01.01.2018 12:49:53",
                    "Статус": "FAILED",
                    "Номер карты": "*7197",
                    "Сумма платежа": -3000.0,
                },
            ],
        ),
    ],
)
def test_get_card_consumption(test_end_date, test_card_consumption, mock_data):
    mock_dataframe = pd.DataFrame(mock_data)
    with patch("pandas.read_excel", return_value=mock_dataframe) as mock_read:
        result = src.utils.get_card_consumption(test_end_date)
        assert result == test_card_consumption
        assert mock_read.called


@pytest.mark.parametrize(
    "test_end_date, test_top_transactions, mock_data",
    [
        (
            "31.01.2018",
            [
                {"date": "01.01.2018", "amount": 3000.0, "category": "Переводы", "description": "Линзомат ТЦ Юность"},
                {"date": "06.01.2018", "amount": 1065.9, "category": "Супермаркеты", "description": "Пятёрочка"},
                {"date": "04.01.2018", "amount": 316.0, "category": "Красота", "description": "OOO Balid"},
                {"date": "04.01.2018", "amount": 73.06, "category": "Супермаркеты", "description": "Magazin 25"},
                {"date": "05.01.2018", "amount": 21.0, "category": "Красота", "description": "OOO Balid"},
            ],
            [
                {
                    "Дата операции": "04.01.2018 14:05:08",
                    "Дата платежа": "06.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -1065.9,
                    "Категория": "Супермаркеты",
                    "Описание": "Пятёрочка",
                },
                {
                    "Дата операции": "03.01.2018 15:03:35",
                    "Дата платежа": "04.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -73.06,
                    "Категория": "Супермаркеты",
                    "Описание": "Magazin 25",
                },
                {
                    "Дата операции": "03.01.2018 14:55:21",
                    "Дата платежа": "05.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -21.0,
                    "Категория": "Красота",
                    "Описание": "OOO Balid",
                },
                {
                    "Дата операции": "01.01.2018 20:27:51",
                    "Дата платежа": "04.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -316.0,
                    "Категория": "Красота",
                    "Описание": "OOO Balid",
                },
                {
                    "Дата операции": "01.01.2018 12:49:53",
                    "Дата платежа": "01.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -3000.0,
                    "Категория": "Переводы",
                    "Описание": "Линзомат ТЦ Юность",
                },
            ],
        ),
        (
            1,
            [
                {"date": "01.01.2018", "amount": 3000.0, "category": "Переводы", "description": "Линзомат ТЦ Юность"},
                {"date": "06.01.2018", "amount": 1065.9, "category": "Супермаркеты", "description": "Пятёрочка"},
                {"date": "04.01.2018", "amount": 316.0, "category": "Красота", "description": "OOO Balid"},
                {"date": "04.01.2018", "amount": 73.06, "category": "Супермаркеты", "description": "Magazin 25"},
                {"date": "05.01.2018", "amount": 21.0, "category": "Красота", "description": "OOO Balid"},
            ],
            [
                {
                    "Дата операции": "04.01.2018 14:05:08",
                    "Дата платежа": "06.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -1065.9,
                    "Категория": "Супермаркеты",
                    "Описание": "Пятёрочка",
                },
                {
                    "Дата операции": "03.01.2018 15:03:35",
                    "Дата платежа": "04.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -73.06,
                    "Категория": "Супермаркеты",
                    "Описание": "Magazin 25",
                },
                {
                    "Дата операции": "03.01.2018 14:55:21",
                    "Дата платежа": "05.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -21.0,
                    "Категория": "Красота",
                    "Описание": "OOO Balid",
                },
                {
                    "Дата операции": "01.01.2018 20:27:51",
                    "Дата платежа": "04.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -316.0,
                    "Категория": "Красота",
                    "Описание": "OOO Balid",
                },
                {
                    "Дата операции": "01.01.2018 12:49:53",
                    "Дата платежа": "01.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -3000.0,
                    "Категория": "Переводы",
                    "Описание": "Линзомат ТЦ Юность",
                },
            ],
        ),
        (
            "31",
            [
                {"date": "01.01.2018", "amount": 3000.0, "category": "Переводы", "description": "Линзомат ТЦ Юность"},
                {"date": "06.01.2018", "amount": 1065.9, "category": "Супермаркеты", "description": "Пятёрочка"},
                {"date": "04.01.2018", "amount": 316.0, "category": "Красота", "description": "OOO Balid"},
                {"date": "04.01.2018", "amount": 73.06, "category": "Супермаркеты", "description": "Magazin 25"},
                {"date": "05.01.2018", "amount": 21.0, "category": "Красота", "description": "OOO Balid"},
            ],
            [
                {
                    "Дата операции": "04.01.2018 14:05:08",
                    "Дата платежа": "06.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -1065.9,
                    "Категория": "Супермаркеты",
                    "Описание": "Пятёрочка",
                },
                {
                    "Дата операции": "03.01.2018 15:03:35",
                    "Дата платежа": "04.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -73.06,
                    "Категория": "Супермаркеты",
                    "Описание": "Magazin 25",
                },
                {
                    "Дата операции": "03.01.2018 14:55:21",
                    "Дата платежа": "05.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -21.0,
                    "Категория": "Красота",
                    "Описание": "OOO Balid",
                },
                {
                    "Дата операции": "01.01.2018 20:27:51",
                    "Дата платежа": "04.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -316.0,
                    "Категория": "Красота",
                    "Описание": "OOO Balid",
                },
                {
                    "Дата операции": "01.01.2018 12:49:53",
                    "Дата платежа": "01.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -3000.0,
                    "Категория": "Переводы",
                    "Описание": "Линзомат ТЦ Юность",
                },
            ],
        ),
        (
            "31.01.2018",
            [
                {"date": "01.01.2018", "amount": 3000.0, "category": "Переводы", "description": "Линзомат ТЦ Юность"},
                {"date": "06.01.2018", "amount": 1065.9, "category": "Супермаркеты", "description": "Пятёрочка"},
                {"date": "04.01.2018", "amount": 316.0, "category": "Красота", "description": "OOO Balid"},
                {"date": "04.01.2018", "amount": 73.06, "category": "Супермаркеты", "description": "Magazin 25"},
                {"date": "05.01.2018", "amount": 21.0, "category": "Красота", "description": "OOO Balid"},
            ],
            [
                {
                    "Дата операции": "04.01.2018 14:05:08",
                    "Дата платежа": "06.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -1065.9,
                    "Категория": "Супермаркеты",
                    "Описание": "Пятёрочка",
                },
                {
                    "Дата операции": "03.01.2018 15:03:35",
                    "Дата платежа": "04.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -73.06,
                    "Категория": "Супермаркеты",
                    "Описание": "Magazin 25",
                },
                {
                    "Дата операции": "03.01.2018 14:55:21",
                    "Дата платежа": "05.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -21.0,
                    "Категория": "Красота",
                    "Описание": "OOO Balid",
                },
                {
                    "Дата операции": "01.01.2018 20:27:51",
                    "Дата платежа": "04.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -316.0,
                    "Категория": "Красота",
                    "Описание": "OOO Balid",
                },
                {
                    "Дата операции": "01.01.2018 12:49:53",
                    "Дата платежа": "01.01.2018",
                    "Статус": "OK",
                    "Номер карты": "*7197",
                    "Сумма платежа": -3000.0,
                    "Категория": "Переводы",
                    "Описание": "Линзомат ТЦ Юность",
                },
                {
                    "Дата операции": "01.01.2018 12:49:53",
                    "Статус": "FAILED",
                    "Номер карты": "*7197",
                    "Сумма платежа": -3000.0,
                    "Категория": "Переводы",
                    "Описание": "Линзомат ТЦ Юность",
                    "Дата платежа": "01.01.2018",
                },
            ],
        ),
    ],
)
def test_get_top_transactions(test_end_date, test_top_transactions, mock_data):
    mock_dataframe = pd.DataFrame(mock_data)
    with patch("pandas.read_excel", return_value=mock_dataframe) as mock_read:
        result = src.utils.get_top_transactions(test_end_date)
        assert result == test_top_transactions
        assert mock_read.called


MOCK_FILE_DATA_CURRENCY = json.dumps({"user_currencies": ["USD", "EUR"]})
MOCK_API_RESPONSE_USD = {
    "Realtime Currency Exchange Rate": {"1. From_Currency Code": "USD", "5. Exchange Rate": "90.50"}
}
MOCK_API_RESPONSE_EUR = {
    "Realtime Currency Exchange Rate": {"1. From_Currency Code": "EUR", "5. Exchange Rate": "100.20"}
}


def test_get_currency_rates():
    with patch("src.utils.os.getenv", return_value="FAKE_API_KEY") as mock_getenv:
        with patch("src.utils.open", mock_open(read_data=MOCK_FILE_DATA_CURRENCY)) as mock_open_file:
            mock_response_usd = MagicMock()
            mock_response_usd.status_code = 200
            mock_response_usd.json.return_value = MOCK_API_RESPONSE_USD

            mock_response_eur = MagicMock()
            mock_response_eur.status_code = 200
            mock_response_eur.json.return_value = MOCK_API_RESPONSE_EUR

            with patch("src.utils.requests.get", side_effect=[mock_response_usd, mock_response_eur]) as mock_get:
                with patch("src.utils.time.sleep") as mock_sleep:
                    result = src.utils.get_currency_rates()
                    expected_result = [{"currency": "USD", "rate": "90.50"}, {"currency": "EUR", "rate": "100.20"}]
                    assert result == expected_result
                    mock_getenv.assert_called_once_with("API_KEY")
                    assert mock_open_file.called
                    assert mock_get.call_count == 2
                    assert mock_sleep.call_count == 2


MOCK_FILE_DATA_STOCKS = json.dumps({"user_stocks": ["AAPL", "AMZN", "GOOGL", "MSFT", "TSLA"]})
MOCK_API_RESPONSE_AAPL = {"Global Quote": {"01. symbol": "AAPL", "05. price": "262.3600"}}
MOCK_API_RESPONSE_AMZN = {"Global Quote": {"01. symbol": "AMZN", "05. price": "232.0700"}}
MOCK_API_RESPONSE_GOOGL = {"Global Quote": {"01. symbol": "GOOGL", "05. price": "311.7800"}}
MOCK_API_RESPONSE_MSFT = {"Global Quote": {"01. symbol": "MSFT", "05. price": "469.7500"}}
MOCK_API_RESPONSE_TSLA = {"Global Quote": {"01. symbol": "AAPL", "05. price": "428.7800"}}


def test_get_stocks_price():
    with patch("src.utils.os.getenv", return_value="FAKE_API_KEY") as mock_getenv:
        with patch("src.utils.open", mock_open(read_data=MOCK_FILE_DATA_STOCKS)) as mock_open_file:
            mock_response_aapl = MagicMock()
            mock_response_aapl.status_code = 200
            mock_response_aapl.json.return_value = MOCK_API_RESPONSE_AAPL

            mock_response_amzn = MagicMock()
            mock_response_amzn.status_code = 200
            mock_response_amzn.json.return_value = MOCK_API_RESPONSE_AMZN

            mock_response_googl = MagicMock()
            mock_response_googl.status_code = 200
            mock_response_googl.json.return_value = MOCK_API_RESPONSE_GOOGL

            mock_response_msft = MagicMock()
            mock_response_msft.status_code = 200
            mock_response_msft.json.return_value = MOCK_API_RESPONSE_MSFT

            mock_response_tsla = MagicMock()
            mock_response_tsla.status_code = 200
            mock_response_tsla.json.return_value = MOCK_API_RESPONSE_TSLA
            with patch(
                "src.utils.requests.get",
                side_effect=[
                    mock_response_aapl,
                    mock_response_amzn,
                    mock_response_googl,
                    mock_response_msft,
                    mock_response_tsla,
                ],
            ) as mock_get:
                with patch("src.utils.time.sleep") as mock_sleep:
                    result = src.utils.get_stocks_price()
                    expected_result = [
                        {"stock": "AAPL", "price": "262.3600"},
                        {"stock": "AMZN", "price": "232.0700"},
                        {"stock": "GOOGL", "price": "311.7800"},
                        {"stock": "MSFT", "price": "469.7500"},
                        {"stock": "TSLA", "price": "428.7800"},
                    ]
                    assert result == expected_result
                    mock_getenv.assert_called_once_with("API_KEY")
                    assert mock_open_file.called
                    assert mock_get.call_count == 5
                    assert mock_sleep.call_count == 5


test_file_operations = Path(__file__).parent.parent / "data" / "operations.xlsx"


@pytest.mark.parametrize(
    "test_file, test_data_operations, test_exception, mock_data",
    [
        (1, "Файл должен быть указан в формате строки!", ValueError, None),
        (
            str(test_file_operations),
            [
                {"Дата операции": "04.01.2018 14:05:08", "Дата платежа": "06.01.2018"},
                {"Дата операции": "03.01.2018 15:03:35", "Дата платежа": "04.01.2018"},
                {"Дата операции": "03.01.2018 14:55:21", "Дата платежа": "05.01.2018"},
            ],
            None,
            [
                {"Дата операции": "04.01.2018 14:05:08", "Дата платежа": "06.01.2018"},
                {"Дата операции": "03.01.2018 15:03:35", "Дата платежа": "04.01.2018"},
                {"Дата операции": "03.01.2018 14:55:21", "Дата платежа": "05.01.2018"},
            ],
        ),
    ],
)
def test_get_transactions(test_file, test_data_operations, test_exception, mock_data):
    if test_exception is not None:
        with pytest.raises(test_exception) as exc_info:
            src.utils.get_transactions(test_file)
        assert str(exc_info.value) == test_data_operations
    else:
        mock_dataframe = pd.DataFrame(mock_data)
        with patch("pandas.read_excel", return_value=mock_dataframe) as mock_read:
            result = src.utils.get_transactions(test_file)
            assert result == test_data_operations
            assert mock_read.called
