import numpy as np

def summary(returns, periods=252):
    r = returns.dropna()
    equity = (1 + r).cumprod()
    peak = equity.cummax().clip(lower=1)
    return {
        "CAGR": equity.iloc[-1] ** (periods / len(r)) - 1,
        "MaxDrawdown": (equity / peak - 1).min(),
        "Sharpe": r.mean() / r.std() * np.sqrt(periods),
    }

if __name__ == "__main__":
    import pandas as pd
    prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
    returns = prices.pct_change()
    for bank in prices.columns:
        print(bank, {k: round(float(v), 3) for k, v in summary(returns[bank]).items()})