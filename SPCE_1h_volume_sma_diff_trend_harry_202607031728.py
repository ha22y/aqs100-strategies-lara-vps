"""SPCE 1h volume sma_diff trend  (gen 2026-07-03 17:28:54)
Launch via 05_alpha_launch_pad.py only (sets PYTHONPATH). v9 thin shell.
"""
import numpy as np
import pandas as pd
from ibkr_deployment.engine import StrategyEngine

CONFIG = {
    "strategy_name": "SPCE_1h_volume_sma_diff_trend_harry_202607031728",
    "symbol": "SPCE",
    "interval": "1h",
    "feature": "volume",
    "model": "sma_diff",
    "buy_type": "trend",
    "length": 15,
    "entry_threshold": 0.9000000000000026,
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
    "tp_pct": 0.3,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 1.0,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 2.318574369865703,
    "backtest_optimized_mdd": 0.9765297948906976,
    "backtest_optimized_annual_return": 1.926603148684611,
    "backtest_optimized_calmar": 1.972907696994801,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 9,
    "__timestamp": "2026-07-03 17:28:54",
}

def transform(series, length):
    '''Percentage difference from SMA'''
    sma = series.rolling(length).mean().replace(0, float('nan'))
    return (series / sma - 1)


def generate_signal(transformed, entry, exit_th):
    '''Bidirectional: Long >= entry, Short <= -entry'''
    signal = np.where(transformed.shift(1) >= entry, 1,
                     np.where(transformed.shift(1) <= -entry, -1, np.nan))
    return pd.Series(signal).ffill().fillna(0).astype(int)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
