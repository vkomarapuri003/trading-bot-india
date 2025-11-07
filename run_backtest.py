# run_backtest.py
from data import download_ohlc
from indicators import add_common_indicators
from strategies import combined_signals
from ml_filter import build_ml_dataset, train_ml_model
from advanced_backtester import AdvancedBacktester

symbols = ['TCS.NS','INFY.NS']
start = '2024-01-01'
end = '2024-12-31'
for s in symbols:
    df = download_ohlc(s, start, end)
    df = add_common_indicators(df)
    signals = combined_signals(df)
    X,y = build_ml_dataset(df, signals)
    model = train_ml_model(X,y)
    bt = AdvancedBacktester(df, s, model=model)
    hist, trades = bt.run(signals)
    print('Done for', s)
