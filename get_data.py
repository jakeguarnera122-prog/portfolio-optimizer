"""
Day 1: Pull historical price data for the portfolio project.
Run this once to download data, then ill load the CSV in future scripts
instead of re-pulling from yfinance every time.
"""

import yfinance as yf
import pandas as pd

TICKERS = [
    "AAPL", "MSFT", "NVDA",      # Tech
    "JNJ", "UNH", "PFE", "LLY",  # Healthcare
    "JPM", "GS",                 # Financials
    "XOM", "CVX",                # Energy
    "PG", "KO",                  # Consumer staples
    "AMZN", "HD",                # Consumer discretionary
    "CAT",                       # Industrials
    "AGG",                       # Bonds (diversifier)
    "GLD",                       # Commodities (diversifier)
]

START_DATE = "2013-01-01"   # covers 2020 crash
END_DATE = None             # None = pulls through today

def main():
    print(f"Pulling data for {len(TICKERS)} tickers...")

    data = yf.download(TICKERS, start=START_DATE, end=END_DATE)
    adj_close = data["Close"]  # yfinance auto-adjusts Close by default now

    print("\nShape of data:", adj_close.shape)
    print("\nMissing values per ticker:")
    print(adj_close.isna().sum())

    adj_close.to_csv("prices.csv")
    print("\nSaved to prices.csv")

if __name__ == "__main__":
    main()