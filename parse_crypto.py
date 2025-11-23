import requests
from bs4 import BeautifulSoup
import argparse


def clean_price(price_str: str) -> float:
    """Преобразует строку вида '$1,234.56' → 1234.56"""
    price_str = price_str.replace("$", "").replace(",", "").strip()
    try:
        return float(price_str)
    except ValueError:
        return 0.0


def parse_tokens():
    url = "https://etherscan.io/tokens"

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/121.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # На странице список токенов находится в таблице с <tbody>
    tbody = soup.find("tbody")
    if not tbody:
        raise RuntimeError("Не удалось найти таблицу токенов — возможно, изменилась структура сайта.")

    rows = tbody.find_all("tr")

    tokens = []

    for row in rows:
        cols = row.find_all("td")
        if len(cols) < 3:
            continue

        # название
        name_tag = cols[1].find("a")
        if not name_tag:
            continue

        name = name_tag.text.strip()

        # ссылка
        link = "https://etherscan.io" + name_tag.get("href")

        # цена
        price_text = cols[2].text.strip()
        price = clean_price(price_text)

        tokens.append({
            "name": name,
            "price": price,
            "link": link
        })

    # сортируем по цене (дорогие → вверх)
    tokens.sort(key=lambda x: x["price"], reverse=True)

    return tokens


def main():
    parser = argparse.ArgumentParser(description="Парсер криптовалют с Etherscan")
    parser.add_argument(
        "-n", "--number",
        type=int,
        default=10,
        help="Количество записей для вывода"
    )
    args = parser.parse_args()

    tokens = parse_tokens()

    for token in tokens[:args.number]:
        print(f"{token['name']}: ${token['price']} — {token['link']}")


if __name__ == "__main__":
    main()
