def ma_crossover(price, fast=50, slow=200, cost=0.001):
    signal = (price.rolling(fast).mean() > price.rolling(slow).mean()).astype(int)
    position = signal.shift(1).fillna(0)
    trades = position.diff().abs().fillna(0)
    return position * price.pct_change() - trades * cost
def momentum(prices, lookback=12, top=0.2, cost=0.001):
    monthly = prices.resample("ME").last()
    score = monthly.shift(1) / monthly.shift(lookback) - 1
    n = max(1, int(monthly.shape[1] * top))
    picks = score.rank(axis=1, ascending=False) <= n
    weights = picks.astype(float) / n
    held = weights.shift(1).fillna(0)
    turnover = held.diff().abs().sum(axis=1)
    returns = monthly.pct_change(fill_method=None)
    return (held * returns).sum(axis=1) - turnover * cost