from unittest.mock import patch

import src.utils
import src.views


@patch("src.utils.greating")
@patch("src.utils.get_card_consumption")
@patch("src.utils.get_top_transactions")
@patch("src.utils.get_currency_rates")
@patch("src.utils.get_stocks_price")
def test_home_page_display(mock_stocks, mock_currency, mock_transactions, mock_consumption, mock_greeting):
    mock_greeting.return_value = "Добрый вечер"
    mock_consumption.return_value = [
        {"last_digits": "4556", "total_spent": 64681.8, "cashback": 646.82},
        {"last_digits": "7197", "total_spent": 44914.98, "cashback": 449.15},
    ]
    mock_transactions.return_value = [
        {
            "date": "24.01.2018",
            "amount": 115909.42,
            "category": "Переводы",
            "description": "Перевод Кредитная карта. ТП 10.2 RUR",
        },
        {
            "date": "25.01.2018",
            "amount": 30000.0,
            "category": "Наличные",
            "description": "Снятие в банкомате Райффайзенбанк",
        },
        {
            "date": "25.01.2018",
            "amount": 22500.0,
            "category": "Наличные",
            "description": "Снятие в банкомате Райффайзенбанк",
        },
        {"date": "22.01.2018", "amount": 13414.0, "category": "Одежда и обувь", "description": "Mans drebju skapis"},
        {
            "date": "17.01.2018",
            "amount": 7196.8,
            "category": "Наличные",
            "description": "Операция в других кредитных организациях RCONNECT C2C MCMS MOSCOW RUS",
        },
    ]
    mock_currency.return_value = [
        {"currency": "USD", "rate": "80.48500000"},
        {"currency": "EUR", "rate": "94.17800000"},
    ]
    mock_stocks.return_value = [
        {"stock": "AAPL", "price": "262.3600"},
        {"stock": "AMZN", "price": "240.9300"},
        {"stock": "GOOGL", "price": "314.3400"},
        {"stock": "MSFT", "price": "478.5100"},
        {"stock": "TSLA", "price": "432.9600"},
    ]

    date = "31.01.2018"
    result = src.views.home_page_display(date)

    assert result["greeting"] == "Добрый вечер"
    assert result["cards"] == [
        {"last_digits": "4556", "total_spent": 64681.8, "cashback": 646.82},
        {"last_digits": "7197", "total_spent": 44914.98, "cashback": 449.15},
    ]
    assert result["top_transactions"] == [
        {
            "date": "24.01.2018",
            "amount": 115909.42,
            "category": "Переводы",
            "description": "Перевод Кредитная карта. ТП 10.2 RUR",
        },
        {
            "date": "25.01.2018",
            "amount": 30000.0,
            "category": "Наличные",
            "description": "Снятие в банкомате Райффайзенбанк",
        },
        {
            "date": "25.01.2018",
            "amount": 22500.0,
            "category": "Наличные",
            "description": "Снятие в банкомате Райффайзенбанк",
        },
        {"date": "22.01.2018", "amount": 13414.0, "category": "Одежда и обувь", "description": "Mans drebju skapis"},
        {
            "date": "17.01.2018",
            "amount": 7196.8,
            "category": "Наличные",
            "description": "Операция в других кредитных организациях RCONNECT C2C MCMS MOSCOW RUS",
        },
    ]
    assert result["currency_rates"] == [
        {"currency": "USD", "rate": "80.48500000"},
        {"currency": "EUR", "rate": "94.17800000"},
    ]
    assert result["stock_prices"] == [
        {"stock": "AAPL", "price": "262.3600"},
        {"stock": "AMZN", "price": "240.9300"},
        {"stock": "GOOGL", "price": "314.3400"},
        {"stock": "MSFT", "price": "478.5100"},
        {"stock": "TSLA", "price": "432.9600"},
    ]

    mock_consumption.assert_called_once_with(date)
    mock_transactions.assert_called_once_with(date)
