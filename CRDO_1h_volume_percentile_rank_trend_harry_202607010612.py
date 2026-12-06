"""CRDO 1h volume percentile_rank trend  (gen 2026-07-01 06:12:42)
Launch via 05_alpha_launch_pad.py only (sets PYTHONPATH). v9 thin shell.
"""
import numpy as np
import pandas as pd
from ibkr_deployment.engine import StrategyEngine

CONFIG = {
    "strategy_name": "CRDO_1h_volume_percentile_rank_trend_harry_202607010612",
    "symbol": "CRDO",
    "interval": "1h",
    "feature": "volume",
    "model": "percentile_rank",
    "buy_type": "trend",
    "length": 200,
    "entry_threshold": 25.0,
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
    "sl_pct": 0.17,
    "tp_pct": 0.04,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.8177843609837682,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 1.499935781894268,
    "backtest_optimized_mdd": 0.6542274887870145,
    "backtest_optimized_annual_return": 0.9538445705769988,
    "backtest_optimized_calmar": 1.457970792920206,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 9,
    "__timestamp": "2026-07-01 06:12:42",
}

def transform(series, length):
    '''Rolling percentile rank, centred at 0 ([-50, 50])'''
    def _pct_rank(x):
        return (x[:-1] < x[-1]).sum() / max(len(x) - 1, 1) * 100
    return series.rolling(window=length).apply(_pct_rank, raw=True) - 50


def generate_signal(transformed, entry, exit_th):
    '''Bidirectional: Long >= entry, Short <= -entry'''
    signal = np.where(transformed.shift(1) >= entry, 1,
                     np.where(transformed.shift(1) <= -entry, -1, np.nan))
    return pd.Series(signal).ffill().fillna(0).astype(int)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
