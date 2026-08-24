Portfolio Optimization & Risk Analytics Tool:

**Live Dashboard:** https://portfolio-optimizer-jaguar.streamlit.app/

A Python based tool that builds an optimized investment portfolio using Modern Portfolio Theory, I chose to measure its risk with industry standard metrics, and stress tests it against real historical market crashes.

What This Does and why its important:
Data collection — Pulls 10+ years of historical price data for 18 diversified tickers spanning tech, healthcare, financials, energy, consumer staples, and diversifiers (bonds, gold) via the yfinance API.

Portfolio optimization — Solves for the Maximum Sharpe Ratio portfolio using mean variance optimization (Modern Portfolio Theory), plotting the efficient frontier.

Risk analytics — Calculates Value at Risk (VaR), Conditional Value at Risk (CVaR), maximum drawdown, and the Sortino ratio.

Stress testing — Runs the optimized portfolio through the 2008 Financial Crisis and 2020 COVID Crash, benchmarked against the S&P 500 (SPY).

Backtesting — Compares buy-and-hold vs. annual rebalancing to illustrate the risk/return trade-off of each approach.
Key Results

Optimized Portfolio (Max Sharpe):

Expected Annual Return: 32.96%
Volatility: 20.42%
Sharpe Ratio: 1.42

Risk Metrics:

1 Day VaR (95%): -1.86%
1 Day CVaR (95%): -2.79%
Max Drawdown: -24.30%
Sortino Ratio: 2.02

Stress Test — 2008 Financial Crisis:

	Portfolio	S&P 500
Total Return	-38.94%	-45.96%
Max Drawdown	-56.11%	-55.19%

Stress Test — 2020 COVID Crash:

	Portfolio	S&P 500
Total Return	+13.04%	-9.18%
Max Drawdown	-22.29%	-33.72%

Backtest — Buy & Hold vs. Annual Rebalancing:

	Total Return	Max Drawdown
Buy & Hold	+24,176%	-59.03%
Annual Rebalance	+8,252%	-23.89%

Key Takeaways:
The optimizer's allocation outperformed the S&P 500 during both major crashes tested, though the comparison is more nuanced for 2008 than 2020.

Rebalancing substantially reduces drawdown risk at the cost of some upside, illustrating the core trade off in portfolio management between return maximization and risk control.

Mean variance optimization on trailing data tends to concentrate in recent winners (here: NVDA, LLY, GLD) — a known real-world limitation of the model, not a flaw in this implementation.

Methodology note: Portfolio weights were optimized using return/covariance data from 2013 onward, then tested against the 2008 crisis using a longer data pull back to 2006. This means the 2008 test is somewhat hindsight-informed — a real portfolio manager in 2007 wouldn't have had access to the post-2013 return data that shaped these weights. The 2020 test doesn't have this issue, since 2020 falls within the original optimization window.

Tools Used:
Python, pandas, NumPy, SciPy (scipy.optimize), Matplotlib, yfinance

Project Structure
├── get_data.py                 # Day 1: pull price data
├── explore_data.py             # Day 2: returns, expected returns, covariance matrix
├── optimize_portfolio.py       # Day 3: efficient frontier optimization
├── risk_metrics.py             # Day 4: VaR, CVaR, max drawdown, Sortino
├── get_extended_data.py        # Day 5: extended history + SPY benchmark
├── stress_test.py              # Day 5: 2008 & 2020 stress tests
├── backtest_rebalancing.py     # Day 7: buy-and-hold vs. rebalancing
└── project_notes.md            # Full build notes and talking points

About Me:
Built by Jacob Guarnera! I am a student studying Economics and Finance at the University of Cincinnati, currently working toward securities licensing. This project was built to apply portfolio theory and risk management concepts hands on.
