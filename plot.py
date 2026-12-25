import pandas as pd
import matplotlib.pyplot as plt

prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
(prices / prices.iloc[0]).plot(figsize=(12, 6))
plt.title("Growth of $1 invested in January 2011")
plt.savefig("price_check.png")
plt.show()

print(prices.shape)
print(prices.pct_change().abs().max())