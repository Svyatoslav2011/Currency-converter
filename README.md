# Конвертер валют / Currency converter / 货币转换器

Скрипт на Python, который получает актуальные курсы валют через ExchangeRate-API и конвертирует указанную сумму из базовой валюты в целевую / A Python script that retrieves current exchange rates via the ExchangeRate API and converts the specified amount from the base currency to the target currency. / 一个用Python编写的脚本，通过ExchangeRate API获取最新的汇率，并将指定金额从基础货币转换为目标货币。

## Как установить? / How to Download? / 如何安装？

1. Убедитесь, что установлен Python 3 / Make sure Python 3 is installed / 请确认已安装 Python 3
2. Установите зависимости / Establish the dependencies / 安装依赖项：
    ```bash
    pip install -r requirements.txt
3. Получите бесплатный API-ключ на сайте ExchangeRate-API / Get a free API key on the ExchangeRate-API website / 在ExchangeRate-API网站上获取免费API密钥
4. Создайте в корне проекта файл .env и добавьте туда ключ / Create a .env file in the project root and add the key there / 在项目根目录创建一个 .env 文件，并将密钥添加到其中:
    ```bash
    EXCHANGE_API_KEY=your_key

## Как запустить? / How to launch? / 怎么启动？

Запуск со значениями по умолчанию (RUB -> USD, сумма 1000) / Launch with default values (USD -> RUB, amount 1000) / 使用默认值启动（RUB -> CNY，金额1000:
    ```bash
    python main.py

Запуск с собственными аргументами / Launching with custom arguments / 使用自定义参数启动:
    ```bash
    python main.py --base RUB --target KZT --amount 100000

## Цель проекта / The goal of the project / 项目目标

Код написан в образовательных целях. Проект демонстрирует работу с HTTP-запросами (requests), обработку JSON, исключений (HTTPError), аргуметов командной строки (argparse) и хранение секретов в переменных окружения (.env) / The code was written for educational purposes. The project demonstrates working with HTTP requests (requests), processing JSON, exceptions (HTTPError), command-line arguments (argparse), and storing secrets in environment variables (.env). / 代码仅用于教育目的。 该项目演示了使用 HTTP 请求（requests）、处理 JSON、异常（HTTPError）、命令行参数（argparse）以及将密钥存储在环境变量（.env）中的方法。