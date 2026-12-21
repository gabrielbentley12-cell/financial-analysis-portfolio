"""Download adjusted daily prices for the study and save them to data/prices.csv.

Run once (or whenever you want fresh data):
    .venv/bin/python scripts/download_data.py

Saving a CSV keeps the notebook reproducible: anyone who clones the repo
gets exactly the numbers in the write-up, even if Yahoo's data changes.
"""
from pathlib import Path

import pandas as pd
import yfinance as yf

TICKERS = {
    "SPY": "US large-cap stocks (S&P 500)",
    "AGG": "US investment-grade bonds",
    "QQQ": "Nasdaq-100 (tech-heavy growth)",
    "VTI": "Total US stock market",
    "EFA": "International developed stocks",
    "^IRX": "13-week T-bill yield (risk-free rate, in %)",
}
START = "2004-01-01"
OUT = Path(__file__).resolve().parents[1] / "data" / "prices.csv"


def main() -> None:
    columns = {}
    for ticker in TICKERS:  # one at a time: parallel downloads can lock yfinance's cache
        df = yf.download(ticker, start=START, auto_adjust=True, progress=False, threads=False)
        if df.empty:
            raise RuntimeError(f"No data returned for {ticker}")
        columns[ticker] = df["Close"].squeeze()
        print(f"{ticker:5s} {len(df):5d} rows  {df.index[0].date()} -> {df.index[-1].date()}")
    prices = pd.DataFrame(columns).rename(columns={"^IRX": "TBILL"})
    prices.index.name = "Date"
    OUT.parent.mkdir(exist_ok=True)
    prices.to_csv(OUT, float_format="%.6f")
    print(f"Saved {prices.shape} to {OUT}")


if __name__ == "__main__":
    main()
