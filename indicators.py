# indicators.py
import pandas as pd
import numpy as np
import pandas_ta as ta

def add_common_indicators(df: pd.DataFrame):
    df = df.copy()
    df['ema9'] = df['Close'].ewm(span=9).mean()
    df['ema20'] = df['Close'].ewm(span=20).mean()
    df['ema50'] = df['Close'].ewm(span=50).mean()
    df['rsi14'] = ta.rsi(df['Close'], length=14)
    macd = ta.macd(df['Close'])
    if 'MACD_12_26_9' in macd.columns:
        df['macd'] = macd['MACD_12_26_9']
        df['macd_sig'] = macd['MACDs_12_26_9']
    bb = ta.bbands(df['Close'], length=20, std=2.0)
    if 'BBL_20_2.0' in bb.columns:
        df['bb_l'] = bb['BBL_20_2.0']
        df['bb_u'] = bb['BBU_20_2.0']
    tr = np.maximum(df['High'] - df['Low'], np.maximum(abs(df['High'] - df['Close'].shift(1)), abs(df['Low'] - df['Close'].shift(1))))
    df['atr14'] = tr.rolling(14).mean()
    df['typ'] = (df['High'] + df['Low'] + df['Close']) / 3
    df['cum_vp'] = (df['typ'] * df['Volume']).cumsum()
    df['cum_v'] = df['Volume'].cumsum()
    df['vwap'] = df['cum_vp'] / df['cum_v']
    return df
