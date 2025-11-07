# data.py - fetch historical data (yfinance or kite export)
import yfinance as yf
import pandas as pd

def download_ohlc(symbol, start, end, interval='15m'):
    df = yf.download(symbol, start=start, end=end, interval=interval, progress=False)
    if df.empty:
        raise ValueError('No data for ' + symbol)
    return df.dropna()
