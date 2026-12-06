"""COHR 1h volume bbands_pct trend  (gen 2026-07-01 06:12:42)
Launch via 05_alpha_launch_pad.py only (sets PYTHONPATH). v9 thin shell.
"""
import numpy as np
import pandas as pd
from ibkr_deployment.engine import StrategyEngine

CONFIG = {
    "strategy_name": "COHR_1h_volume_bbands_pct_trend_harry_202607010612",
    "symbol": "COHR",
    "interval": "1h",
    "feature": "volume",
    "model": "bbands_pct",
    "buy_type": "trend",
    "length": 90,
    "entry_threshold": 0.2,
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
    "tp_pct": 0.2,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 1.0,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 1.368597915152584,
    "backtest_optimized_mdd": 0.8357576857078743,
    "backtest_optimized_annual_return": 0.859684246668418,
    "backtest_optimized_calmar": 1.028628586215487,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 9,
    "__timestamp": "2026-07-01 06:12:42",
}

def transform(series, length):
    '''Bollinger Bands percent, centred at 0 ([-0.5, 0.5])'''
    rolling = series.rolling(window=length)
    sma = rolling.mean()
    std = rolling.std()
    upper = sma + 2 * std
    lower = sma - 2 * std
    band_width = (upper - lower).replace(0, float('nan'))
    return ((series - lower) / band_width) - 0.5


def generate_signal(transformed, entry, exit_th):
    '''Bidirectional: Long >= entry, Short <= -entry'''
    signal = np.where(transformed.shift(1) >= entry, 1,
                     np.where(transformed.shift(1) <= -entry, -1, np.nan))
    return pd.Series(signal).ffill().fillna(0).astype(int)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
