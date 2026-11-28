# Does Portfolio Optimisation Beat Equal Weights?

Mean-variance optimization is the textbook way to build a portfolio, but its inputs, especially expected returns, are hard to estimate. This project tests whether optimised portfolios actually beat simply splitting money equally ($\frac{1}{N}$) when they only use information available at the time.
A 2009 study by DeMiguel et al. found that compared to a benchmark method of equal allocation of wealth to $N$ assets, none of the methods of optimization used, such as minimum-variance and mean-variance, reliably performed better. <br>


## Plan

Starting after the first 60 months, each month:

1. Estimate expected excess returns ($\mu$) and the covariance matrix ($\Sigma$) from the previous 60 months only.
2. Build three long-only portfolios:
   - **Equal weight** ($\frac{1}{N}$)
   - **Minimum variance**, with weights $\propto \Sigma^{-1}1$
   - **Maximum Sharpe**, with weights $\propto \Sigma^{-1}\mu$
3. Hold each for one month and record its return, after 10 bp of transaction costs per unit of turnover.

The portfolios will be compared on annualised return, volatility, Sharpe ratio, maximum drawdown and turnover. As an extension, the project will test whether shrinking Σ toward its diagonal makes the optimised portfolios more stable.

## Data

Monthly total returns for 12 ETFs across asset classes, from Yahoo Finance via `yfinance` (prices adjusted for dividends and splits):

| Asset class | ETFs |
|---|---|
| US stocks | SPY, IWM |
| International stocks | EFA, EEM |
| Bonds | TLT, IEF, LQD |
| Gold and real estate | GLD, VNQ |
| Sectors | XLE, XLK, XLV |

Prices are downloaded once and cached in `data/prices.csv`. Delete that file to re-download.

## Project structure

```
etf-optimisation/
├── data/                    # cached price data
├── notebooks/analysis.ipynb # analysis and charts
├── results/                 # output tables and figures
└── src/
    ├── data.py              # download prices, compute monthly returns
    ├── weights.py           # portfolio weights (to do)
    ├── backtest.py          # rolling backtest (to do)
    └── metrics.py           # performance metrics (to do)
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install yfinance pandas numpy matplotlib jupyter
```

Run from the project root:

```python
import sys; sys.path.insert(0, "src")
from data import load_returns
returns = load_returns()   # monthly returns, one column per ETF
```

## Reference

DeMiguel, V., Garlappi, L., & Uppal, R. (2009). Optimal versus Naive Diversification: How Inefficient Is the 1/N Portfolio Strategy? The Review of Financial Studies, 22(5), 1915–1953. http://www.jstor.org/stable/30226017