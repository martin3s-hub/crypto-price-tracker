import argparse
import requests
import csv
from datetime import datetime
from pathlib import Path
import time

def get_crypto_price(
    crypto_id: str,
    currency: str = "eur",
    retries: int = 1,
    wait_seconds: int = 5
) -> float:
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": crypto_id,
        "vs_currencies": currency
    }

    for attempt in range(retries + 1):
        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()

            if crypto_id not in data:
                raise ValueError(f"Criptomoeda '{crypto_id}' não encontrada")

            return data[crypto_id][currency]

        if response.status_code == 429:
            if attempt < retries:
                retry_after = response.headers.get("Retry-After")

                wait = int(retry_after) if retry_after and retry_after.isdigit() else wait_seconds

                print(
                    f"Rate limit atingido (429). "
                    f"A tentar novamente em {wait} segundos..."
                )

                time.sleep(wait)
                continue

        raise RuntimeError(f"Erro na API: {response.status_code}")


def save_to_csv(crypto: str, currency: str, price: float):
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)

    file_path = data_dir / "prices.csv"
    file_exists = file_path.exists()

    with open(file_path, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["timestamp", "crypto", "currency", "price"])

        writer.writerow([
            datetime.now().isoformat(timespec="seconds"),
            crypto,
            currency,
            price
        ])


def parse_args():
    parser = argparse.ArgumentParser(
        description="Consulta o preço atual de uma criptomoeda (CoinGecko)"
    )
    parser.add_argument(
        "crypto",
        help="ID da criptomoeda (ex: bitcoin, ethereum)"
    )
    parser.add_argument(
        "--currency",
        default="eur",
        help="Moeda de conversão (ex: eur, usd)"
    )
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Executa a consulta sem guardar no ficheiro CSV"
    )

    return parser.parse_args()

def main():
    args = parse_args()

    try:
        price = get_crypto_price(args.crypto.lower(), args.currency.lower())
        print(
            f"Preço atual de {args.crypto.capitalize()} "
            f"({args.currency.upper()}): {price}"
        )

        if not args.no_save:
            save_to_csv(args.crypto.lower(), args.currency.lower(), price)

    except (ValueError, RuntimeError) as e:
        print(e)


if __name__ == "__main__":
    main()
