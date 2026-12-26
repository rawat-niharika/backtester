import pandas as pd
import matplotlib.pyplot as plt
from strategies import momentum

prices = pd.read_csv("momentum_prices.csv", index_col=0, parse_dates=True)
monthly = prices.resample("ME").last()
r = pd.DataFrame({
    "momentum": momentum(prices),
    "equal-weight": monthly.pct_change(fill_method=None).mean(axis=1),
}).iloc[13:]

equity = (1 + r).cumprod()
equity.plot(title="Growth of $1", figsize=(10, 5))
plt.savefig("results/growth.png")

(equity / equity.cummax().clip(lower=1) - 1).plot(title="Drawdown", figsize=(10, 5))
plt.savefig("results/drawdown.png")
plt.show()