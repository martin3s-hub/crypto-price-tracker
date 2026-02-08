Ler em: [Português](README.pt.md) | [English](README.md)

# 📈 Crypto Price Tracker

Ferramenta de linha de comandos em **Python** para consultar preços de criptomoedas através da **API pública da CoinGecko**, guardar histórico em CSV e gerar gráficos de evolução de preços.

Este projeto foi desenvolvido com foco em **boas práticas reais**: uso de APIs, CLI, ambientes virtuais, gestão de dependências, persistência de dados e visualização.

---

## 🚀 Funcionalidades

* Consulta de preços de criptomoedas (CoinGecko API)
* Interface de linha de comandos com `argparse`
* Suporte a múltiplas moedas (EUR, USD, etc.)
* Persistência de histórico em CSV
* Tratamento de erros da API (incluindo rate limit – HTTP 429)
* Retry automático respeitando `Retry-After`
* Geração de gráficos com **pandas** + **matplotlib**
* Histórico de gráficos (ficheiros não são sobrescritos)

---

## 🛠️ Instalação

```bash
git clone <URL_DO_REPOSITORIO>
cd crypto-price-tracker
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## ▶️ Utilização

### Consultar preço (guarda no CSV)

```bash
python main.py bitcoin
```

### Consultar noutra moeda

```bash
python main.py bitcoin --currency usd
```

### Consultar sem guardar dados

```bash
python main.py bitcoin --no-save
```

---

## 📊 Gráficos

### Gerar gráfico para uma cripto/moeda específica

```bash
python grafico.py bitcoin eur
```

### Gerar gráficos para todas as criptos e moedas existentes no CSV

```bash
python grafico.py --all
```

📌 Os gráficos são guardados na pasta `charts/` com **timestamp**, permitindo manter histórico de execuções.

---

## 📁 Estrutura do Projeto

```text
crypto-price-tracker/
├── main.py              # CLI e consulta à API
├── grafico.py           # Geração de gráficos a partir do CSV
├── requirements.txt     # Dependências do projeto
├── README.md            # Documentação
├── data/
│   ├── prices.csv       # Histórico de preços
│   └── .gitkeep
└── charts/
    └── .gitkeep
```

---

## 🧠 Notas Técnicas

O projeto segue boas práticas de desenvolvimento Python:

* Separação de responsabilidades
* Gestão de dependências com `venv` e `requirements.txt`
* Tratamento explícito de erros
* Organização clara de ficheiros e pastas
* Código reutilizável e extensível

---

## 🔗 API

Dados fornecidos por:
👉 [https://www.coingecko.com/](https://www.coingecko.com/)

---

## 📌 Estado do Projeto

✔️ **Versão estável – v1.0.0**
