"""
Day 5.2: Stress test the Max Sharpe portfolio against real historical crashes
(2008 Financial Crisis, 2020 COVID Crash) and benchmark against SPY (S&P 500).
"""
 
import pandas as pd
import matplotlib.pyplot as plt
 
# Define the crisis windows we're testing against
CRISES = {
    "2008 Financial Crisis": ("2007-10-01", "2009-03-31"),
    "2020 COVID Crash": ("2020-02-01", "2020-04-30"),
}
 
def cumulative_return(returns_series):
    """Total return over a period, from a series of daily returns."""
    return (1 + returns_series).prod() - 1
 
def max_drawdown(returns_series):
    """Worst peak-to-trough decline within a period."""
    cumulative = (1 + returns_series).cumprod()
    running_max = cumulative.cummax()
    drawdown = (cumulative - running_max) / running_max
    return drawdown.min()
 
def main():
    prices = pd.read_csv("prices_extended.csv", index_col=0, parse_dates=True)
    weights = pd.read_csv("max_sharpe_weights.csv", index_col=0).squeeze("columns")
 
    daily_returns = prices.pct_change().dropna()
 
    # Build the portfolio's return series using your optimized weights
    portfolio_returns = daily_returns[weights.index] @ weights.values
    portfolio_returns.name = "Portfolio"
 
    benchmark_returns = daily_returns["SPY"]
    benchmark_returns.name = "SPY (S&P 500)"
 
    results = []
 
    for crisis_name, (start, end) in CRISES.items():
        print(f"\n=== {crisis_name} ({start} to {end}) ===")
 
        port_window = portfolio_returns.loc[start:end]
        bench_window = benchmark_returns.loc[start:end]
 
        port_total_return = cumulative_return(port_window)
        bench_total_return = cumulative_return(bench_window)
        port_max_dd = max_drawdown(port_window)
        bench_max_dd = max_drawdown(bench_window)
 
        print(f"Portfolio total return: {port_total_return:.2%}")
        print(f"SPY total return:       {bench_total_return:.2%}")
        print(f"Portfolio max drawdown: {port_max_dd:.2%}")
        print(f"SPY max drawdown:       {bench_max_dd:.2%}")
 
        results.append({
            "Crisis": crisis_name,
            "Portfolio Return": port_total_return,
            "SPY Return": bench_total_return,
            "Portfolio Max DD": port_max_dd,
            "SPY Max DD": bench_max_dd,
        })
 
    results_df = pd.DataFrame(results)
    results_df.to_csv("stress_test_results.csv", index=False)
    print("\nSaved stress_test_results.csv")
 
    # --- Plot: portfolio vs SPY during the 2008 crisis (the more dramatic one) ---
    start, end = CRISES["2008 Financial Crisis"]
    port_cum = (1 + portfolio_returns.loc[start:end]).cumprod() * 100
    bench_cum = (1 + benchmark_returns.loc[start:end]).cumprod() * 100
 
    plt.figure(figsize=(12, 6))
    plt.plot(port_cum.index, port_cum, label="Optimized Portfolio", linewidth=2)
    plt.plot(bench_cum.index, bench_cum, label="SPY (S&P 500)", linewidth=2, linestyle="--")
    plt.title("Portfolio vs S&P 500 During the 2008 Financial Crisis")
    plt.xlabel("Date")
    plt.ylabel("Value of $100 Invested")
    plt.legend()
    plt.tight_layout()
    plt.savefig("stress_test_2008.png")
    print("Saved stress_test_2008.png")
 
    # --- Plot: portfolio vs SPY during the 2020 COVID crash ---
    start, end = CRISES["2020 COVID Crash"]
    port_cum_covid = (1 + portfolio_returns.loc[start:end]).cumprod() * 100
    bench_cum_covid = (1 + benchmark_returns.loc[start:end]).cumprod() * 100
 
    plt.figure(figsize=(12, 6))
    plt.plot(port_cum_covid.index, port_cum_covid, label="Optimized Portfolio", linewidth=2)
    plt.plot(bench_cum_covid.index, bench_cum_covid, label="SPY (S&P 500)", linewidth=2, linestyle="--")
    plt.title("Portfolio vs S&P 500 During the 2020 COVID Crash")
    plt.xlabel("Date")
    plt.ylabel("Value of $100 Invested")
    plt.legend()
    plt.tight_layout()
    plt.savefig("stress_test_2020.png")
    print("Saved stress_test_2020.png")
 
if __name__ == "__main__":
    main()