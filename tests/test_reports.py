from unittest.mock import mock_open, patch

import pytest

import src.reports


@pytest.mark.parametrize(
    "test_transactions, test_category, test_date, test_result, test_exception",
    [
        ([], 1, "2018-01", "Категоря должна бысть указана строкой", ValueError),
        (
            [
                {
                    "Дата операции": "04.01.2018 14:05:08",
                    "Дата платежа": "06.01.2018",
                    "Статус": "OK",
                    "Категория": "Супермаркеты",
                },
                {
                    "Дата операции": "03.01.2018 15:03:35",
                    "Дата платежа": "04.01.2018",
                    "Статус": "OK",
                    "Категория": "Супермаркеты",
                },
                {
                    "Дата операции": "03.01.2018 14:55:21",
                    "Дата платежа": "05.01.2018",
                    "Статус": "OK",
                    "Категория": "Супермаркеты",
                },
            ],
            "Супермаркеты",
            "2018-04",
            [
                {
                    "Дата операции": "04.01.2018 14:05:08",
                    "Дата платежа": "06.01.2018",
                    "Статус": "OK",
                    "Категория": "Супермаркеты",
                },
                {
                    "Дата операции": "03.01.2018 15:03:35",
                    "Дата платежа": "04.01.2018",
                    "Статус": "OK",
                    "Категория": "Супермаркеты",
                },
                {
                    "Дата операции": "03.01.2018 14:55:21",
                    "Дата платежа": "05.01.2018",
                    "Статус": "OK",
                    "Категория": "Супермаркеты",
                },
            ],
            None,
        ),
    ],
)
def test_spending_by_category(test_transactions, test_category, test_date, test_result, test_exception):
    with patch("builtins.open", mock_open()):
        if test_exception is not None:
            with pytest.raises(test_exception) as exc_info:
                src.reports.spending_by_category(test_transactions, test_category, test_date)
            assert str(exc_info.value) == test_result
        else:
            result_df = src.reports.spending_by_category(test_transactions, test_category, test_date)
            result_list = result_df.to_dict("records")
            assert result_list == test_result
