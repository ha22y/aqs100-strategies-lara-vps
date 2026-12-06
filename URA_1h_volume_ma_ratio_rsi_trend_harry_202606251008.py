"""URA 1h volume_ma_ratio rsi trend  (gen 2026-06-25 10:08:00)
Launch via 05_alpha_launch_pad.py only (sets PYTHONPATH). v9 thin shell.
"""
import numpy as np
import pandas as pd
from ibkr_deployment.engine import StrategyEngine

CONFIG = {
    "strategy_name": "URA_1h_volume_ma_ratio_rsi_trend_harry_202606251008",
    "symbol": "URA",
    "interval": "1h",
    "feature": "volume_ma_ratio",
    "model": "rsi",
    "buy_type": "trend",
    "length": 9,
    "entry_threshold": 10.0,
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
    "sl_pct": 0.06,
    "tp_pct": 0.045,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.3558381685231831,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 1.634309576273306,
    "backtest_optimized_mdd": 0.2846705348185465,
    "backtest_optimized_annual_return": 0.5653154494812151,
    "backtest_optimized_calmar": 1.985858669361604,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 9,
    "__timestamp": "2026-06-25 10:08:00",
}

def transform(series, length):
    '''Relative Strength Index, zero-centered ([-50, 50])'''
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window=length, min_periods=length).mean()
    avg_loss = loss.rolling(window=length, min_periods=length).mean().replace(0, float('nan'))
    rs = avg_gain / avg_loss
    return (100 - (100 / (1 + rs))) - 50


def generate_signal(transformed, entry, exit_th):
    '''Bidirectional: Long >= entry, Short <= -entry'''
    signal = np.where(transformed.shift(1) >= entry, 1,
                     np.where(transformed.shift(1) <= -entry, -1, np.nan))
    return pd.Series(signal).ffill().fillna(0).astype(int)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
