"""KTOS 1h volume_ma_ratio zscore trend  (gen 2026-07-01 06:12:42)
Launch via 05_alpha_launch_pad.py only (sets PYTHONPATH). v9 thin shell.
"""
import numpy as np
import pandas as pd
from ibkr_deployment.engine import StrategyEngine

CONFIG = {
    "strategy_name": "KTOS_1h_volume_ma_ratio_zscore_trend_harry_202607010612",
    "symbol": "KTOS",
    "interval": "1h",
    "feature": "volume_ma_ratio",
    "model": "zscore",
    "buy_type": "trend",
    "length": 180,
    "entry_threshold": 0.75,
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
    "tp_pct": 0.04,
    "tsl_pct": 0.095,
    "max_drawdown_pct": 0.48223410758068574,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "TSL/TP",
    "backtest_optimized_sharpe": 2.100272352169625,
    "backtest_optimized_mdd": 0.3857872860645486,
    "backtest_optimized_annual_return": 0.9707350447525273,
    "backtest_optimized_calmar": 2.516244261585404,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 9,
    "__timestamp": "2026-07-01 06:12:42",
}

def transform(series, length):
    '''Z-score normalization'''
    sma = series.rolling(window=length).mean()
    std = series.rolling(window=length).std().replace(0, float('nan'))
    return (series - sma) / std


def generate_signal(transformed, entry, exit_th):
    '''Bidirectional: Long >= entry, Short <= -entry'''
    signal = np.where(transformed.shift(1) >= entry, 1,
                     np.where(transformed.shift(1) <= -entry, -1, np.nan))
    return pd.Series(signal).ffill().fillna(0).astype(int)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
