import argparse
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime


def gerar_grafico(crypto: str, currency: str):
    csv_path = Path("data") / "prices.csv"

    if not csv_path.exists():
        print("Ficheiro prices.csv não encontrado.")
        return

    df = pd.read_csv(csv_path)

    df_filtrado = df[
        (df["crypto"] == crypto) &
        (df["currency"] == currency)
    ]

    if df_filtrado.empty:
        print("Não existem dados para essa cripto/moeda.")
        return

    df_filtrado["timestamp"] = pd.to_datetime(df_filtrado["timestamp"])
    df_filtrado = df_filtrado.sort_values("timestamp")

    plt.figure(figsize=(10, 5))
    plt.plot(df_filtrado["timestamp"], df_filtrado["price"], marker="o")
    plt.title(f"Evolução do preço: {crypto} ({currency.upper()})")
    plt.xlabel("Data")
    plt.ylabel(f"Preço ({currency.upper()})")
    plt.grid(True)

    charts_dir = Path("charts")
    charts_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y_%m_%d_T-%H-%M-%S")
    output_file = charts_dir / f"{crypto}_{currency}_{timestamp}.png"

    plt.savefig(output_file)
    plt.close()

    print(f"Gráfico gerado em: {output_file}")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Gera gráfico de evolução de preço a partir do CSV"
    )
    parser.add_argument(
        "crypto",
        nargs="?",
        help="Criptomoeda (ex: bitcoin)"
    )
    parser.add_argument(
        "currency",
        nargs="?",
        help="Moeda (ex: eur, usd)"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Gera gráficos para todas as criptos e moedas"
    )
    return parser.parse_args()


def main():
    args = parse_args()
    csv_path = Path("data") / "prices.csv"

    if not csv_path.exists():
        print("Ficheiro prices.csv não encontrado.")
        return

    df = pd.read_csv(csv_path)

    if args.all:
        grupos = df.groupby(["crypto", "currency"])
        for (crypto, currency), _ in grupos:
            gerar_grafico(crypto, currency)
        return

    if not args.crypto or not args.currency:
        print("Erro: indica crypto e currency ou usa --all")
        return

    gerar_grafico(args.crypto.lower(), args.currency.lower())


if __name__ == "__main__":
    main()
