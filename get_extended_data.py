"""
Day 5: I pulled extended history for the tickers in TICKERS and saved it to prices_extended.csv. This will be used in the next notebook to calculate returns and risk metrics.
"""

import yfinance as yf
import pandas as pd
 
TICKERS = [
    "AAPL", "MSFT", "NVDA", "JNJ", "UNH", "PFE", "JPM", "GS",
    "XOM", "CVX", "PG", "KO", "AMZN", "HD", "CAT", "AGG", "GLD", "LLY"
]
BENCHMARK = "SPY"  # tracks the S&P 500
 
START_DATE = "2006-01-01"  # far enough back to capture the 2008 crisis
END_DATE = None
 
def main():
    all_tickers = TICKERS + [BENCHMARK]
    print(f"Pulling extended history for {len(all_tickers)} tickers back to {START_DATE}...")
 
    data = yf.download(all_tickers, start=START_DATE, end=END_DATE)
    adj_close = data["Close"]
 
    print("\nShape of data:", adj_close.shape)
    print("\nMissing values per ticker (some may be higher if a ticker didn't exist yet):")
    print(adj_close.isna().sum())
 
    adj_close.to_csv("prices_extended.csv")
    print("\nSaved prices_extended.csv")
 
if __name__ == "__main__":
    main()