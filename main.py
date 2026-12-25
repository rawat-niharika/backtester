import pandas as pd
from metric import summary
from strategies import ma_crossover

prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)

for bank in prices.columns:
    price = prices[bank]
    results = {
        "strategy": ma_crossover(price).iloc[200:],
        "buy-hold": price.pct_change().iloc[200:],
    }
    for name, returns in results.items():
        print(bank, name, {k: round(float(v), 3) for k, v in summary(returns).items()})
print("\nCost check")
for bank in prices.columns:
    price = prices[bank]
    for cost in [0, 0.001, 0.0025]:
        r = ma_crossover(price, cost=cost).iloc[200:]
        print(bank, cost, round(float(summary(r)["CAGR"]), 3))

    signal = price.rolling(50).mean() > price.rolling(200).mean()
    changes = signal.astype(int).diff().abs().iloc[200:].sum()
    print(bank, "buys and sells:", int(changes))