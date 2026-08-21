"""
Day 3: Efficient Frontier & Optimization
Solves for the Max Sharpe Ratio portfolio using scipy's optimizer

"""

import numpy as np
import pandas as pd
from scipy.optimize import minimize
 
RISK_FREE_RATE = 0.04  # approx T-bill rate, used in Sharpe ratio
 
def load_inputs():
    expected_returns = pd.read_csv("expected_returns.csv", index_col=0).squeeze("columns")
    cov_matrix = pd.read_csv("cov_matrix.csv", index_col=0)
    return expected_returns, cov_matrix
 
def portfolio_return(weights, expected_returns):
    """Weighted average return: sum(weight_i * return_i)."""
    return np.dot(weights, expected_returns)
 
def portfolio_volatility(weights, cov_matrix):
    """Portfolio standard deviation: sqrt(w^T * Sigma * w)."""
    variance = weights @ cov_matrix @ weights
    return np.sqrt(variance)
 
def negative_sharpe(weights, expected_returns, cov_matrix):
    """Negative Sharpe ratio (so scipy's minimize() can maximize Sharpe)."""
    ret = portfolio_return(weights, expected_returns)
    vol = portfolio_volatility(weights, cov_matrix)
    sharpe = (ret - RISK_FREE_RATE) / vol
    return -sharpe
 
def main():
    expected_returns, cov_matrix = load_inputs()
    n_assets = len(expected_returns)
 
    # Constraints: weights must sum to 1 (fully invested, no leverage)
    constraints = ({'type': 'eq', 'fun': lambda w: np.sum(w) - 1})
    # Bounds: no short-selling, each weight between 0% and 100%
    bounds = tuple((0, 1) for _ in range(n_assets))
    # Starting guess: equal weight across all assets
    initial_guess = np.array([1 / n_assets] * n_assets)
 
    # --- Solve for MAX SHARPE portfolio ---
    result_max_sharpe = minimize(
        negative_sharpe,
        initial_guess,
        args=(expected_returns.values, cov_matrix.values),
        method='SLSQP',
        bounds=bounds,
        constraints=constraints
    )
    max_sharpe_weights = result_max_sharpe.x
 
    print("\n=== Max Sharpe Portfolio ===")
    for ticker, w in zip(expected_returns.index, max_sharpe_weights):
        if w > 0.001:  # only show meaningful allocations
            print(f"{ticker}: {w:.2%}")
 
    ret = portfolio_return(max_sharpe_weights, expected_returns.values)
    vol = portfolio_volatility(max_sharpe_weights, cov_matrix.values)
    print(f"\nExpected Return: {ret:.2%}")
    print(f"Volatility: {vol:.2%}")
    print(f"Sharpe Ratio: {(ret - RISK_FREE_RATE) / vol:.2f}")
 
    # Save weights for use in later days (stress testing, backtesting)
    pd.Series(max_sharpe_weights, index=expected_returns.index).to_csv("max_sharpe_weights.csv")
    print("\nSaved max_sharpe_weights.csv")
 
if __name__ == "__main__":
    main()