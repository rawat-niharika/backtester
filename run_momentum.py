from data import load_prices
from metric import summary
from strategies import momentum

tickers = """RY TD BNS BMO CM NA MFC SLF GWO IFC POW ENB TRP CNQ SU IMO CVE
CNR CP WSP CAE BCE T RCI-B FTS EMA ATD L MRU DOL SAP AEM FNV WPM TECK-B
CCO OTEX CSU MG""".split()

prices = load_prices([t + ".TO" for t in tickers])
prices.to_csv("momentum_prices.csv")
print(prices.isna().sum()[lambda x: x > 0])

monthly = prices.resample("ME").last()
results = {
    "momentum": momentum(prices),
    "equal-weight": monthly.pct_change(fill_method=None).mean(axis=1),
}
for name, r in results.items():
    dev = r.iloc[13:].loc[:"2020-12-31"]
    print(name, {k: round(float(v), 3) for k, v in summary(dev, periods=12).items()})

print("\nLookback comparison, 2012-2020")
for lookback in [3, 6, 12]:
    r = momentum(prices, lookback=lookback).iloc[13:].loc[:"2020-12-31"]
    print(lookback, {k: round(float(v), 3) for k, v in summary(r, periods=12).items()})