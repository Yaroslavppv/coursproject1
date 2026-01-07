from datetime import datetime
from pathlib import Path

import src.reports
import src.services
import src.utils
import src.views

file_operations = Path(__file__).parent / "data" / "operations.xlsx"


def main():
    print("Программа: Привет! Добро пожаловать в программу работы с банковскими транзакциями.")
    while True:
        try:
            print("Введите дату в формате (ДД.ММ.ГГГГ) для отображения информации")
            user_input = input()
            try:
                datetime.strptime(user_input, "%d.%m.%Y")
                print("Внимание: выполняю анализ данных, подождите немного")
                print(src.views.home_page_display(user_input))
                break
            except ValueError:
                continue
        except ValueError:
            continue
    print("Продолжаем, работаем с инвесткопилкой")
    while True:
        try:
            print("Введите дату в формате (ГГГГ-ММ) для отображения информации")
            user_input_mouth = input()
            try:
                datetime.strptime(user_input_mouth, "%Y-%m")
                print("Введите желаемый лимит для отображения (10, 50, 100)")
                user_input = int(input())
                if user_input in (10, 50, 100):
                    print(
                        src.services.investment_bank(
                            str(user_input_mouth), src.utils.get_transactions(str(file_operations)), int(user_input)
                        )
                    )
                    break
                else:
                    continue
            except ValueError:
                continue
        except ValueError:
            continue
    print("Продолжаем, работаем с тратами по категориям")
    while True:
        try:
            print("Введите дату в формате (ГГГГ-ММ) для отображения информации")
            user_input_date = input()
            try:
                datetime.strptime(user_input_date, "%Y-%m")
                print("Введите желаемую категорию")
                user_input_category = input()
                print(
                    src.reports.spending_by_category(
                        src.utils.get_transactions(str(file_operations)), user_input_category, user_input_date
                    )
                )
                break
            except ValueError:
                continue
        except ValueError:
            continue


if __name__ == "__main__":
    main()
