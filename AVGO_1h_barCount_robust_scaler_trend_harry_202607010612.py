"""AVGO 1h barCount robust_scaler trend  (gen 2026-07-01 06:12:42)
Launch via 05_alpha_launch_pad.py only (sets PYTHONPATH). v9 thin shell.
"""
import numpy as np
import pandas as pd
from ibkr_deployment.engine import StrategyEngine

CONFIG = {
    "strategy_name": "AVGO_1h_barCount_robust_scaler_trend_harry_202607010612",
    "symbol": "AVGO",
    "interval": "1h",
    "feature": "barCount",
    "model": "robust_scaler",
    "buy_type": "trend",
    "length": 10,
    "entry_threshold": 1.15,
    "exit_threshold": 0.0,
    "client_id": 0,
    "tws_port": 7497,
    "tws_host": "127.0.0.1",
    "bar_size_setting": "1 hour",
    "duration_str": "2 D",
    "data_source": "redis",
    "order_mode": "dispatcher",
    "trade_mode": "BOTH",
    "sleep_seconds": 30,
    "max_position_size": 1,
    "paper_trading_mode": True,
    "sl_pct": 0.0,
    "tp_pct": 0.1,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.4353262657963342,
    "benchmarks": ['QQQ', 'XLK'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 1.569810158071216,
    "backtest_optimized_mdd": 0.3482610126370674,
    "backtest_optimized_annual_return": 0.4880611008458406,
    "backtest_optimized_calmar": 1.401423309345461,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 9,
    "__timestamp": "2026-07-01 06:12:42",
}

def transform(series, length):
    '''Robust scaling using median and IQR'''
    median = series.rolling(window=length).median()
    q1 = series.rolling(window=length).quantile(0.25)
    q3 = series.rolling(window=length).quantile(0.75)
    iqr = (q3 - q1).replace(0, float('nan'))
    return (series - median) / iqr


def generate_signal(transformed, entry, exit_th):
    '''Bidirectional: Long >= entry, Short <= -entry'''
    signal = np.where(transformed.shift(1) >= entry, 1,
                     np.where(transformed.shift(1) <= -entry, -1, np.nan))
    return pd.Series(signal).ffill().fillna(0).astype(int)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
