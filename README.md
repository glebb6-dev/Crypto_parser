Парсер списка с сайта:  
https://etherscan.io/tokens

## Что делает программа

- Загружает HTML-страницу с токенами.
- Извлекает:
  - название токена (тикер),
  - цену в USD,
  - ссылку на страницу токена,
- Преобразует цены в числа (`$1,234.56 → 1234.56`).
- Сортирует список по убыванию цены.
- Позволяет вывести нужное количество записей с помощью аргумента `-n`.

## Установка

```bash
git clone <URL_ВАШЕГО_РЕПОЗИТОРИЯ>
cd crypto-parser
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
