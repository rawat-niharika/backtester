def ma_crossover(price, fast=50, slow=200, cost=0.001):
    signal = (price.rolling(fast).mean() > price.rolling(slow).mean()).astype(int)
    position = signal.shift(1).fillna(0)
    trades = position.diff().abs().fillna(0)
    return position * price.pct_change() - trades * cost