🌍 Read this in: [English](README.md) | [Português](README.pt.md)

# 📈 Crypto Price Tracker

Command-line tool written in **Python** to fetch cryptocurrency prices using the **CoinGecko public API**, store historical data in CSV format, and generate price evolution charts.

This project was developed with a strong focus on **real-world Python best practices**: API consumption, CLI design, virtual environments, dependency management, data persistence, and data visualization.

---

## 🚀 Features

* Fetch current cryptocurrency prices via CoinGecko (REST API)
* Command-line interface built with `argparse`
* Support for multiple fiat currencies (EUR, USD, etc.)
* Historical data persistence in CSV format
* Robust API error handling (including HTTP 429 rate limiting)
* Automatic retry logic respecting the `Retry-After` header
* Price evolution charts generated with **pandas** and **matplotlib**
* Chart history preserved (files are never overwritten)

---

## 🛠️ Installation

```bash
git clone <REPOSITORY_URL>
cd crypto-price-tracker
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## ▶️ Usage

### Fetch cryptocurrency price (saved to CSV)

```bash
python main.py bitcoin
```

### Fetch price in a different currency

```bash
python main.py bitcoin --currency usd
```

### Fetch price without saving data

```bash
python main.py bitcoin --no-save
```

---

## 📊 Charts

### Generate a chart for a specific crypto / currency

```bash
python grafico.py bitcoin eur
```

### Generate charts for all crypto / currency pairs in the CSV

```bash
python grafico.py --all
```

📌 Charts are saved to the `charts/` directory with a **timestamp**, allowing full historical tracking and comparison between runs.

---

## 📁 Project Structure

```text
crypto-price-tracker/
├── main.py              # CLI and API interaction
├── grafico.py           # Chart generation from CSV data
├── requirements.txt     # Project dependencies
├── README.md            # Documentation
├── data/
│   ├── prices.csv       # Price history
│   └── .gitkeep
└── charts/
    └── .gitkeep
```

---

## 🧠 Technical Notes

This project follows common best practices found in production-level Python projects:

* Clear separation of responsibilities between modules
* Dependency management with `venv` and `requirements.txt`
* Explicit error handling and input validation
* Consistent file and directory organization
* Modular and easily extensible codebase

---

## 🔗 API

Data provided by:
👉 [https://www.coingecko.com/](https://www.coingecko.com/)

---

## 📌 Project Status

✔️ **Stable release – v1.0.0**


