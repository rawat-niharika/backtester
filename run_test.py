import pandas as pd
from metric import summary
from strategies import momentum

prices = pd.read_csv("momentum_prices.csv", index_col=0, parse_dates=True)
monthly = prices.resample("ME").last()

results = {
    "momentum": momentum(prices, lookback=12),
    "equal-weight": monthly.pct_change(fill_method=None).mean(axis=1),
}
for name, r in results.items():
    test = r.loc["2021-01-01":]
    print(name, {k: round(float(v), 3) for k, v in summary(test, periods=12).items()})