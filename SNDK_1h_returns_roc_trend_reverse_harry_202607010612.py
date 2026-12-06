"""SNDK 1h returns roc trend_reverse  (gen 2026-07-01 06:12:42)
Launch via 05_alpha_launch_pad.py only (sets PYTHONPATH). v9 thin shell.
"""
import numpy as np
import pandas as pd
from ibkr_deployment.engine import StrategyEngine

CONFIG = {
    "strategy_name": "SNDK_1h_returns_roc_trend_reverse_harry_202607010612",
    "symbol": "SNDK",
    "interval": "1h",
    "feature": "returns",
    "model": "roc",
    "buy_type": "trend_reverse",
    "length": 55,
    "entry_threshold": 0.1399999999999998,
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
    "sl_pct": 0.12,
    "tp_pct": 0.16,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.5465062150751554,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 2.091646164868151,
    "backtest_optimized_mdd": 0.4372049720601243,
    "backtest_optimized_annual_return": 1.670276796951748,
    "backtest_optimized_calmar": 3.820351788501738,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 9,
    "__timestamp": "2026-07-01 06:12:42",
}

def transform(series, length):
    '''Rate of Change'''
    return (series / series.shift(length)) - 1


def generate_signal(transformed, entry, exit_th):
    '''Reverse bidirectional: Short >= entry, Long <= -entry'''
    signal = np.where(transformed.shift(1) >= entry, -1,
                     np.where(transformed.shift(1) <= -entry, 1, np.nan))
    return pd.Series(signal).ffill().fillna(0).astype(int)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
