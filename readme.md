# Momentum and Moving-Average Backtester

Do simple trading rules beat holding Canadian stocks?

## Strategies
- **Moving average:** hold a bank while its 50-day average is above its 200-day average, otherwise cash.
- **Momentum:** each month, hold the 7 of 39 stocks with the best past-year return, skipping the latest month.

Both trade with a signal lag and a 0.1% cost. Data: Yahoo Finance, 2011–2025.

## Results
- The moving-average rule returned less than buy-and-hold on all five banks.
- Momentum returned 25.2% a year vs 19.1% for equal-weight in 2021–2025, but with a lower Sharpe (1.50 vs 1.67).
- The 12-month lookback was chosen on 2012–2020 only, by highest Sharpe.

![Growth](results/growth.png)
![Drawdown](results/drawdown.png)

## Limitations
Survivorship bias, incomplete WSP history, no costs on the benchmark, zero risk-free rate, no taxes.

## Run
    pip install -r requirements.txt
    python data.py
    python main.py
    python run_momentum.py
    python run_test.py
    python charts.py

Built with guidance and starter code from Claude, an AI assistant.