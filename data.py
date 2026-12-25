import yfinance as yf

def load_prices(tickers, start="2011-01-01", end="2026-01-01"):
    data = yf.download(tickers, start=start, end=end, auto_adjust=True)
    return data["Close"].dropna(how="all")

if __name__ == "__main__":
    banks = ["RY.TO", "TD.TO", "BNS.TO", "BMO.TO", "CM.TO"]
    prices = load_prices(banks)
    prices.to_csv("prices.csv")
    print(prices.head())
    print(prices.tail())
    print(prices.isna().sum())