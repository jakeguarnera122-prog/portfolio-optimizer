"""
Day 4: Risk metrics on the Max Sharpe portfolio.
Calculates historical VaR, CVaR, max drawdown, and Sortino ratio.

"""
 
import numpy as np
import pandas as pd
 
RISK_FREE_RATE = 0.04
TRADING_DAYS_PER_YEAR = 252
CONFIDENCE_LEVEL = 0.05  # 5% -> "95% VaR"
 
def main():
    # --- Load data ---
    prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
    weights = pd.read_csv("max_sharpe_weights.csv", index_col=0).squeeze("columns")
 
    daily_returns = prices.pct_change().dropna()
 
    # --- Build the portfolio's daily return series ---
    # This is the actual day-by-day return your optimized portfolio would have earned
    portfolio_daily_returns = daily_returns[weights.index] @ weights.values
    portfolio_daily_returns.name = "portfolio"
 
    # --- Historical VaR ---
    # The 5th percentile of daily returns = the "worst 5% of days" cutoff
    var_95 = np.percentile(portfolio_daily_returns, CONFIDENCE_LEVEL * 100)
    print(f"Historical 1-Day VaR (95%): {var_95:.2%}")
    print("  -> On the worst 5% of days, you'd expect to lose at least this much or more.")
 
    # --- CVaR (Expected Shortfall) ---
    # Average of all returns that fall at or below the VaR cutoff
    cvar_95 = portfolio_daily_returns[portfolio_daily_returns <= var_95].mean()
    print(f"Historical 1-Day CVaR (95%): {cvar_95:.2%}")
    print("  -> Given you're already in the worst 5% of days, this is the average loss.")
 
    # --- Max Drawdown ---
    # 1. Build a cumulative growth curve (what $1 invested would have become over time)
    cumulative = (1 + portfolio_daily_returns).cumprod()
    # 2. Track the running peak of that curve
    running_max = cumulative.cummax()
    # 3. Drawdown = how far below the peak you currently are, at every point in time
    drawdown = (cumulative - running_max) / running_max
    max_drawdown = drawdown.min()
    print(f"\nMax Drawdown: {max_drawdown:.2%}")
    print(f"  -> Worst peak-to-trough decline in the portfolio's history.")
    print(f"  -> Occurred on: {drawdown.idxmin().date()}")
 
    # --- Sortino Ratio ---
    # Like Sharpe, but only penalizes downside volatility
    annualized_return = portfolio_daily_returns.mean() * TRADING_DAYS_PER_YEAR
    downside_returns = portfolio_daily_returns[portfolio_daily_returns < 0]
    downside_std = downside_returns.std() * np.sqrt(TRADING_DAYS_PER_YEAR)
    sortino_ratio = (annualized_return - RISK_FREE_RATE) / downside_std
    print(f"\nSortino Ratio: {sortino_ratio:.2f}")
    print("  -> Like Sharpe, but only counts downside moves as 'risk'.")
 
    # --- Save everything for the write-up later ---
    summary = pd.Series({
        "VaR_95": var_95,
        "CVaR_95": cvar_95,
        "Max_Drawdown": max_drawdown,
        "Sortino_Ratio": sortino_ratio,
        "Annualized_Return": annualized_return,
    })
    summary.to_csv("risk_metrics.csv")
    portfolio_daily_returns.to_csv("portfolio_daily_returns.csv")
    print("\nSaved risk_metrics.csv and portfolio_daily_returns.csv")
 
if __name__ == "__main__":
    main()