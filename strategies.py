# strategies.py
import pandas as pd

def strat_momentum_breakout(df: pd.DataFrame):
    return (df['Close'] > df['ema20']) & (df['Volume'] > 1.5 * df['Volume'].ewm(span=20).mean()) & (df['Close'].shift(1) < df['ema20'].shift(1))

def strat_mean_reversion_scalper(df: pd.DataFrame):
    return (df['Close'] < df.get('bb_l', df['Close'])) & (df['rsi14'] < 35)

def strat_vwap_pullback(df: pd.DataFrame):
    df = df.copy()
    df['date'] = df.index.date
    df['day_open'] = df.groupby('date')['Open'].transform('first')
    return (df['Close'] > df['day_open']) & (df['Close'] < df['vwap'])

def strat_ema_crossover(df: pd.DataFrame):
    return (df['ema9'] > df['ema20']) & (df['ema9'].shift(1) <= df['ema20'].shift(1)) & (df['Volume'] > df['Volume'].ewm(span=20).mean())

def strat_macd_rsi(df: pd.DataFrame):
    return (df['macd'] > df['macd_sig']) & (df['rsi14'] > 50)

def strat_breakout_retest(df: pd.DataFrame, lookback=20):
    high_lb = df['High'].rolling(lookback).max()
    breakout = df['Close'] > high_lb.shift(1)
    retest = (df['Close'] <= high_lb * 1.01) & (df['Close'] >= high_lb * 0.99)
    return retest & breakout.shift(1)

def combined_signals(df: pd.DataFrame):
    s = pd.DataFrame(index=df.index)
    s['mom'] = strat_momentum_breakout(df).astype(int)
    s['mr'] = strat_mean_reversion_scalper(df).astype(int)
    s['vwap'] = strat_vwap_pullback(df).astype(int)
    s['ema'] = strat_ema_crossover(df).astype(int)
    s['macd'] = strat_macd_rsi(df).astype(int)
    s['retest'] = strat_breakout_retest(df).astype(int)
    s['any'] = (s.sum(axis=1) >= 1).astype(int)
    return s
