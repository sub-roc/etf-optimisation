import pandas as pd
from weights import equal_weight, min_variance, max_sharpe, shrink


def run_backtest(returns, rf, window=60, cost=0.001, delta=0.0):
    excess = returns.sub(rf, axis=0) # subtract risk-free rate from monthly returns
    rows = {"Equal weight": [], "Min variance": [], "Max Sharpe": []}

    for t in range(window, len(returns)):
        hist = excess.iloc[t - window : t]
        mu, S = hist.mean().values, shrink(hist.cov().values, delta)
        # below: append weights each month starting at month 60 using a window of the previous 60 months
        rows["Equal weight"].append(equal_weight(len(mu)))
        rows["Min variance"].append(min_variance(S))
        rows["Max Sharpe"].append(max_sharpe(S, mu))

    dates = returns.index[window:] # month-end dates i.e. last day of every month
    r = returns.loc[dates]
    # ^^ returns at the end of each month, w/ the first 60 months dropped since there is no portfolio
    weights = {k: pd.DataFrame(v, index=dates, columns=returns.columns) for k, v in rows.items()}
    # ^^ dict of 3 dataframes w/ monthly weights for each strategy

    gross = pd.DataFrame({k: (w * r).sum(axis=1) for k, w in weights.items()})
    # ^^ multiply weights by returns and sum for all ETFs to return df with monthly returns for each strategy
    turnover = pd.DataFrame({k: w.diff().abs().sum(axis=1) for k, w in weights.items()})
    # ^^ percentage of portfolio size traded per month; sum of absolute monthly change in weights for each strategy
    net = gross - cost * turnover # subtract 10 bp per turnover from gross returns
    return weights, gross, net, turnover