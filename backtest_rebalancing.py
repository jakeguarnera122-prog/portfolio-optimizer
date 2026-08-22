"""
Day 7: Backtest the optimized portfolio two ways -- buy-and-hold vs.
annual rebalancing back to target weights -- and compare the results.
"""
 
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
 
def max_drawdown(cumulative_series):
    running_max = cumulative_series.cummax()
    drawdown = (cumulative_series - running_max) / running_max
    return drawdown.min()
 
def buy_and_hold(daily_returns, target_weights, starting_value=100):
    """
    Simulate letting the portfolio drift with no rebalancing.
    Each asset's dollar value grows/shrinks on its own; weights drift over time.
    """
    dollar_values = target_weights * starting_value  # starting $ allocation per asset
    history = []
 
    for date, day_returns in daily_returns.iterrows():
        dollar_values = dollar_values * (1 + day_returns[target_weights.index])
        history.append(dollar_values.sum())
 
    return pd.Series(history, index=daily_returns.index, name="Buy & Hold")
 
def annual_rebalance(daily_returns, target_weights, starting_value=100):
    """
    Simulate rebalancing back to target weights at the start of each year.
    """
    dollar_values = target_weights * starting_value
    history = []
    current_year = daily_returns.index[0].year
 
    for date, day_returns in daily_returns.iterrows():
        # If we've crossed into a new year, rebalance back to target weights first
        if date.year != current_year:
            total_value = dollar_values.sum()
            dollar_values = target_weights * total_value
            current_year = date.year
 
        dollar_values = dollar_values * (1 + day_returns[target_weights.index])
        history.append(dollar_values.sum())
 
    return pd.Series(history, index=daily_returns.index, name="Annual Rebalance")
 
def main():
    prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
    weights = pd.read_csv("max_sharpe_weights.csv", index_col=0).squeeze("columns")
 
    daily_returns = prices.pct_change().dropna()
 
    bh_series = buy_and_hold(daily_returns, weights)
    rebal_series = annual_rebalance(daily_returns, weights)
 
    bh_total_return = (bh_series.iloc[-1] / bh_series.iloc[0]) - 1
    rebal_total_return = (rebal_series.iloc[-1] / rebal_series.iloc[0]) - 1
 
    bh_max_dd = max_drawdown(bh_series)
    rebal_max_dd = max_drawdown(rebal_series)
 
    print("=== Buy & Hold ===")
    print(f"Total Return: {bh_total_return:.2%}")
    print(f"Max Drawdown: {bh_max_dd:.2%}")
 
    print("\n=== Annual Rebalance ===")
    print(f"Total Return: {rebal_total_return:.2%}")
    print(f"Max Drawdown: {rebal_max_dd:.2%}")
 
    # Save results
    results = pd.DataFrame({
        "Strategy": ["Buy & Hold", "Annual Rebalance"],
        "Total Return": [bh_total_return, rebal_total_return],
        "Max Drawdown": [bh_max_dd, rebal_max_dd],
    })
    results.to_csv("backtest_results.csv", index=False)
    print("\nSaved backtest_results.csv")
 
    # Plot both
    plt.figure(figsize=(12, 6))
    plt.plot(bh_series.index, bh_series, label="Buy & Hold", linewidth=1.5)
    plt.plot(rebal_series.index, rebal_series, label="Annual Rebalance", linewidth=1.5, linestyle="--")
    plt.title("Buy & Hold vs. Annual Rebalancing")
    plt.xlabel("Date")
    plt.ylabel("Value of $100 Invested")
    plt.yscale("log")
    plt.legend()
    plt.tight_layout()
    plt.savefig("backtest_rebalancing.png")
    print("Saved backtest_rebalancing.png")
 
if __name__ == "__main__":
    main()