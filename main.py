import requests
import math
import os
from dotenv import load_dotenv
import argparse
from requests.exceptions import HTTPError



EXCHANGE_API_URL = "https://v6.exchangerate-api.com/v6"
load_dotenv()
API_KEY = os.getenv("API_KEY")


def get_exchange_rates(currency_code):

    """Получает словарь курсов валют к указанной валюте."""

    url = f"{EXCHANGE_API_URL}/{API_KEY}/latest/{currency_code}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data["conversion_rates"]

    except HTTPError as e:
        print(f"Ошибка запроса к API: {e}")
        return None


def convert_amount(amount, rate, target_currency):
    """Конвертация суммы из базовой валюты в целую"""

    target_rate = rate[target_currency]

    converted_amount = amount * target_rate
    return converted_amount


def parse_args():

    """Читает аргументы командной строки"""

    parser = argparse.ArgumentParser(description="Конвертер валют")

    parser.add_argument("--base", default="RUB", help="Базовая валюта")

    parser.add_argument("--target", default="USD", help="Целевая валюта")

    parser.add_argument("--amount", type=float, default=1000.0, help="Сумма денег")
    return parser.parse_args()


def main():
    args = parse_args()

    user_currency = args.base.upper()

    target_currency = args.target.upper()

    amount = args.amount

    rate = get_exchange_rates(user_currency)
    if not rate:
        return

    if target_currency not in rate:
        print(f"Ошибка: Валюта {target_currency} не найдена")
        return
    converted = convert_amount(amount, rate, target_currency)

    result = math.floor(converted * 100) / 100

    print(result, target_currency)



if __name__ == "__main__":
    main()