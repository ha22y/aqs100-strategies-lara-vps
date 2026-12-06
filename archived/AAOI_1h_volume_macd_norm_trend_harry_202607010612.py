"""AAOI 1h volume macd_norm trend  (gen 2026-07-01 06:12:42)
Launch via 05_alpha_launch_pad.py only (sets PYTHONPATH). v9 thin shell.
"""
import numpy as np
import pandas as pd
from ibkr_deployment.engine import StrategyEngine

CONFIG = {
    "strategy_name": "AAOI_1h_volume_macd_norm_trend_harry_202607010612",
    "symbol": "AAOI",
    "interval": "1h",
    "feature": "volume",
    "model": "macd_norm",
    "buy_type": "trend",
    "length": 17,
    "entry_threshold": -0.04,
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
    "tp_pct": 0.06,
    "tsl_pct": 0.055,
    "max_drawdown_pct": 0.7972727681425257,
    "benchmarks": ['QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "TSL/TP",
    "backtest_optimized_sharpe": 1.338750499345927,
    "backtest_optimized_mdd": 0.6378182145140205,
    "backtest_optimized_annual_return": 0.838050283099184,
    "backtest_optimized_calmar": 1.313932816637619,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 9,
    "__timestamp": "2026-07-01 06:12:42",
}

def transform(series, fast_period):
    '''MACD normalized by EMA_slow (scale-invariant)'''
    slow_period = fast_period * 2
    ema_fast = series.ewm(span=fast_period, adjust=False).mean()
    ema_slow = series.ewm(span=slow_period, adjust=False).mean()
    return (ema_fast - ema_slow) / ema_slow.replace(0, float('nan'))


def generate_signal(transformed, entry, exit_th):
    '''Bidirectional: Long >= entry, Short <= -entry'''
    signal = np.where(transformed.shift(1) >= entry, 1,
                     np.where(transformed.shift(1) <= -entry, -1, np.nan))
    return pd.Series(signal).ffill().fillna(0).astype(int)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
