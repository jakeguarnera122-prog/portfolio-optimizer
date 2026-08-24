"""
Streamlit dashboard for the Portfolio Optimization & Risk Analytics project.
Dark/purple theme, Plotly interactive charts.
Run with: streamlit run app.py
"""
 
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
 
st.set_page_config(page_title="Portfolio Optimizer & Risk Analytics", layout="wide")
 
# --- Custom CSS for card-style metrics ---
st.markdown("""
<style>
    div[data-testid="stMetric"] {
        background-color: #1a1625;
        border: 1px solid #a855f7;
        border-radius: 12px;
        padding: 16px 20px;
    }
    div[data-testid="stMetricValue"] {
        color: #d8b4fe;
    }
    h1, h2, h3 {
        color: #f5f3ff;
    }
</style>
""", unsafe_allow_html=True)
 
st.title("📊 Portfolio Optimization & Risk Analytics")
st.caption("Modern Portfolio Theory · Risk Analytics · Historical Stress Testing")
 
# --- Load everything ---
@st.cache_data
def load_data():
    prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
    weights = pd.read_csv("max_sharpe_weights.csv", index_col=0).squeeze("columns")
    expected_returns = pd.read_csv("expected_returns.csv", index_col=0).squeeze("columns")
    cov_matrix = pd.read_csv("cov_matrix.csv", index_col=0)
    risk_metrics = pd.read_csv("risk_metrics.csv", index_col=0).squeeze("columns")
    stress_results = pd.read_csv("stress_test_results.csv")
    backtest_results = pd.read_csv("backtest_results.csv")
    return prices, weights, expected_returns, cov_matrix, risk_metrics, stress_results, backtest_results
 
prices, weights, expected_returns, cov_matrix, risk_metrics, stress_results, backtest_results = load_data()
 
port_return = float(np.dot(weights.values, expected_returns.values))
port_vol = float(np.sqrt(weights.values @ cov_matrix.values @ weights.values))
sharpe = (port_return - 0.04) / port_vol
 
# --- Top metric cards ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Expected Annual Return", f"{port_return:.2%}")
col2.metric("Volatility", f"{port_vol:.2%}")
col3.metric("Sharpe Ratio", f"{sharpe:.2f}")
col4.metric("Sortino Ratio", f"{risk_metrics['Sortino_Ratio']:.2f}")
 
st.divider()
 
# --- Allocation + Risk side by side ---
left, right = st.columns([1, 1])
 
purple_scale = ["#3b0764", "#6b21a8", "#a855f7", "#c084fc", "#d8b4fe", "#e9d5ff", "#f3e8ff"]
 
with left:
    st.subheader("Optimized Portfolio Allocation")
    weights_display = weights[weights > 0.001].sort_values(ascending=False)
    fig_pie = go.Figure(data=[go.Pie(
        labels=weights_display.index,
        values=weights_display.values,
        hole=0.5,
        marker=dict(colors=purple_scale, line=dict(color="#0e0b16", width=2)),
        textfont=dict(color="white"),
    )])
    fig_pie.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#f5f3ff"),
        showlegend=True,
        margin=dict(t=20, b=20, l=20, r=20),
        height=420,
    )
    st.plotly_chart(fig_pie, use_container_width=True)
 
with right:
    st.subheader("Risk Metrics")
    m1, m2 = st.columns(2)
    m1.metric("1-Day VaR (95%)", f"{risk_metrics['VaR_95']:.2%}")
    m2.metric("1-Day CVaR (95%)", f"{risk_metrics['CVaR_95']:.2%}")
    m1.metric("Max Drawdown", f"{risk_metrics['Max_Drawdown']:.2%}")
 
    st.subheader("Stress Test vs. S&P 500")
    stress_melted = stress_results.melt(id_vars="Crisis", value_vars=["Portfolio Return", "SPY Return"],
                                         var_name="Series", value_name="Return")
    fig_stress = px.bar(
        stress_melted, x="Crisis", y="Return", color="Series", barmode="group",
        color_discrete_map={"Portfolio Return": "#a855f7", "SPY Return": "#4b5563"},
    )
    fig_stress.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#f5f3ff"),
        yaxis_tickformat=".0%",
        height=380,
        legend_title_text="",
    )
    st.plotly_chart(fig_stress, use_container_width=True)
 
st.divider()
 
# --- Backtest section ---
st.subheader("Buy & Hold vs. Annual Rebalancing")
bt_col1, bt_col2 = st.columns([1, 1])
 
with bt_col1:
    fig_bt = px.bar(
        backtest_results, x="Strategy", y="Total Return",
        color="Strategy", color_discrete_sequence=["#a855f7", "#d8b4fe"],
    )
    fig_bt.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#f5f3ff"),
        yaxis_tickformat=".0%",
        showlegend=False,
        height=350,
    )
    st.plotly_chart(fig_bt, use_container_width=True)
 
with bt_col2:
    st.write("")
    st.write("")
    st.markdown(
        "Buy & Hold lets winners (like NVDA) run uncapped, producing higher total return "
        "but a deeper drawdown. Annual rebalancing trims winners back to target weights, "
        "sacrificing some upside for meaningfully better downside protection."
    )
    st.dataframe(backtest_results.set_index("Strategy").style.format("{:.2%}"), use_container_width=True)
 
st.divider()
 
# --- Interactive slider ---
st.subheader("Try It: Adjust the Risk-Free Rate")
rf_rate = st.slider("Risk-Free Rate", min_value=0.0, max_value=0.08, value=0.04, step=0.005, format="%.3f")
adjusted_sharpe = (port_return - rf_rate) / port_vol
st.write(f"At a risk-free rate of **{rf_rate:.1%}**, the Sharpe Ratio becomes **{adjusted_sharpe:.2f}**")
 
st.divider()
st.caption("Built by Jacob Guarnera — University of Cincinnati student, Economics & Finance. Full methodology in the project README.")