# ml_filter.py
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score

def build_ml_dataset(df: pd.DataFrame, signals_df: pd.DataFrame, win_horizon=6):
    rows = []
    for idx in range(len(df)):
        if signals_df['any'].iloc[idx] == 1:
            entry_price = df['Close'].iloc[idx]
            future = df['Close'].iloc[idx+1: idx+1+win_horizon]
            if future.empty:
                continue
            max_future = future.max()
            target = 1 if (max_future >= entry_price * 1.005) else 0
            feat = {
                'ema9': df['ema9'].iloc[idx], 'ema20': df['ema20'].iloc[idx], 'ema50': df['ema50'].iloc[idx],
                'rsi14': df['rsi14'].iloc[idx], 'macd': df.get('macd', pd.Series()).iloc[idx] if 'macd' in df.columns else 0,
                'atr14': df['atr14'].iloc[idx], 'vol': df['Volume'].iloc[idx]
            }
            rows.append((feat, target))
    if not rows:
        return None, None
    X = pd.DataFrame([r[0] for r in rows])
    y = pd.Series([r[1] for r in rows])
    return X, y

def train_ml_model(X,y):
    if X is None or X.empty:
        return None
    X_train, X_test, y_train, y_test = train_test_split(X.fillna(0), y, test_size=0.2, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)
    if len(X_test) > 0 and len(set(y_test)) > 1:
        probs = model.predict_proba(X_test)[:,1]
        auc = roc_auc_score(y_test, probs)
        print(f'ML model trained. Test AUC: {auc:.3f}')
    return model
