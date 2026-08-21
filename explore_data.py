"""
Day 2: Clean & explore the price data, then I am calculating the two inputs
Modern Portfolio Theory needs: expected returns and the covariance matrix.
"""
 
import pandas as pd
import matplotlib.pyplot as plt
 
TRADING_DAYS_PER_YEAR = 252
 
def main():
    # data saved on Day 1
    prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
    print("Loaded prices:", prices.shape)
 
    # Check for missing values
    print("\nMissing values per ticker:")
    print(prices.isna().sum())
 
    # --- Sanity check 2: stale prices (same price repeated many days in a row) ---
    # A run of 5+ identical closing prices in a row is worth a second look
    stale_counts = {}
    for col in prices.columns:
        repeats = (prices[col] == prices[col].shift(1)).astype(int)
        # find the longest streak of repeated values
        max_streak = (repeats.groupby((repeats != repeats.shift()).cumsum()).cumsum()).max()
        stale_counts[col] = max_streak
    print("\nLongest run of unchanged price, per ticker:")
    print(pd.Series(stale_counts).sort_values(ascending=False))
 
    # --- Daily returns ---
    daily_returns = prices.pct_change().dropna()
    print("\nDaily returns preview:")
    print(daily_returns.head())
 
    # --- Expected annual returns (mean historical, annualized) ---
    expected_returns = daily_returns.mean() * TRADING_DAYS_PER_YEAR
    print("\nExpected annual returns:")
    print(expected_returns.sort_values(ascending=False))
 
    # --- Covariance matrix (annualized) ---
    cov_matrix = daily_returns.cov() * TRADING_DAYS_PER_YEAR
    print("\nAnnualized covariance matrix shape:", cov_matrix.shape)
 
    # Saving these for Day 3, so we don't recalculate every time
    expected_returns.to_csv("expected_returns.csv")
    cov_matrix.to_csv("cov_matrix.csv")
    print("\nSaved expected_returns.csv and cov_matrix.csv")
 
    # --- Plot 1: price history (normalized to start at 100 so tickers are comparable) ---
    normalized = prices / prices.iloc[0] * 100
    plt.figure(figsize=(12, 6))
    plt.yscale("log")
    for col in normalized.columns:
        plt.plot(normalized.index, normalized[col], label=col, linewidth=1)
    plt.title("Normalized Price History (Start = 100)")
    plt.xlabel("Date")
    plt.ylabel("Normalized Price")
    plt.legend(loc="upper left", fontsize=7, ncol=3)
    plt.tight_layout()
    plt.savefig("price_history.png")
    print("Saved price_history.png")
 
    # --- Plot 2: return distributions ---
    plt.figure(figsize=(12, 6))
    daily_returns.hist(bins=50, figsize=(14, 10))
    plt.tight_layout()
    plt.savefig("return_distributions.png")
    print("Saved return_distributions.png")
 
if __name__ == "__main__":
    main()