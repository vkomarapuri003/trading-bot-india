# advanced_backtester.py
import pandas as pd
from dataclasses import dataclass
import numpy as np
from tqdm import tqdm

@dataclass
class Order:
    symbol: str
    entry_idx: int
    entry_price: float
    qty: int
    stop_price: float
    take_price: float
    exit_idx: int = None
    exit_price: float = None
    pnl: float = None
    strategy: str = None

class AdvancedBacktester:
    def __init__(self, df, symbol, model=None, cash_start=100000.0):
        self.df = df.copy().reset_index()
        self.symbol = symbol
        self.model = model
        self.cash = cash_start
        self.positions = []
        self.history = []
        self.trades = []

    def _compute_qty(self, entry_price, trade_cap=100.0):
        qty = int(trade_cap / entry_price)
        return max(qty, 0)

    def _open_position(self, idx, entry_price, qty, stop_price, take_price, strategy):
        cost = entry_price * qty
        if cost > self.cash:
            return None
        self.cash -= cost
        order = Order(symbol=self.symbol, entry_idx=idx, entry_price=entry_price, qty=qty, stop_price=stop_price, take_price=take_price, strategy=strategy)
        self.positions.append(order)
        return order

    def _close_position(self, order, idx, exit_price):
        proceeds = exit_price * order.qty
        pnl = proceeds - (order.entry_price * order.qty)
        order.exit_idx = idx
        order.exit_price = exit_price
        order.pnl = pnl
        self.cash += proceeds
        self.positions.remove(order)
        self.trades.append(order)

    def run(self, signals_df):
        n = len(self.df)
        for i in tqdm(range(n)):
            row = self.df.iloc[i]
            price = row['Close']
            for pos in list(self.positions):
                if row['Low'] <= pos.stop_price:
                    self._close_position(pos, i, pos.stop_price)
                elif row['High'] >= pos.take_price:
                    self._close_position(pos, i, pos.take_price)
            for strat in ['mom','mr','vwap','ema','macd','retest']:
                if signals_df[strat].iloc[i] == 1 and len(self.positions) < 3:
                    stop = price - 1.5 * row['atr14'] if row['atr14'] > 0 else price * 0.99
                    take = price + 2.0 * (price - stop)
                    qty = self._compute_qty(price)
                    if qty > 0:
                        entry_price = price * 1.0005
                        self._open_position(i, entry_price, qty, stop, take, strat)
            mtm = sum([(row['Close'] - p.entry_price) * p.qty for p in self.positions])
            self.history.append({'dt': row['index'], 'equity': self.cash + mtm})
        last_price = self.df['Close'].iloc[-1]
        for p in list(self.positions):
            self._close_position(p, n-1, last_price)
        return pd.DataFrame(self.history), pd.DataFrame([t.__dict__ for t in self.trades])
