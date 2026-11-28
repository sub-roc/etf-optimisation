# Download ETF prices once and cache them in data/prices.csv, then give back monthly returns.

import os

import pandas as pd
import yfinance as yf

TICKERS = ["SPY", "IWM", "EFA", "EEM", "TLT", "IEF",
           "LQD", "GLD", "VNQ", "XLE", "XLK", "XLV"]


def load_prices():
    if not os.path.exists("data/prices.csv"):
        prices = yf.download(TICKERS, period="max", auto_adjust=True)["Close"]
        empty = prices.columns[prices.isna().all()].tolist()
        if empty:
            raise RuntimeError(f"No prices downloaded for {empty}; try again.")
        prices.to_csv("data/prices.csv")
    return pd.read_csv("data/prices.csv", index_col=0, parse_dates=True)


def load_returns():
    prices = load_prices()
    # Drop the last month if the prices stop before its final business day i.e. incomplete
    last = prices.index[-1]
    if last < last + pd.offsets.BMonthEnd(0):
        prices = prices[prices.index < last.to_period("M").start_time]
    return prices.resample("ME").last().pct_change().dropna()


def load_rf(): # Monthly risk-free rate from the 13-week T-bill yield (^IRX, annual %)
    if not os.path.exists("data/irx.csv"):
        irx = yf.download("^IRX", period="max", auto_adjust=True)["Close"]
        irx.to_csv("data/irx.csv")
    irx = pd.read_csv("data/irx.csv", index_col=0, parse_dates=True)["^IRX"]
    # Month-end yield -> monthly rate and shift to use the yield known at its start
    rf = irx.resample("ME").last() / 100 / 12
    return rf.shift(1).rename("rf")
