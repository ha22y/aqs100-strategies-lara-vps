"""BOLT 1h returns rsi trend_short  (gen 2026-09-03 16:56:31)
Launch via 05_alpha_launch_pad.py only (sets PYTHONPATH). v10 thin shell
(v9 + math-library thread caps).
"""
import os
# Cap math-library thread pools BEFORE numpy/numba load: uncapped, MKL/numba
# commit ~1.6 GB of untouched per-thread buffers per process on a many-core
# box (vs ~174 MB capped), exhausting the Windows commit limit at scale.
# setdefault so the launcher (05, THREAD_CAP_ENV) or an operator can override;
# this guards spawn paths that bypass the launcher (watchdog, manual runs).
for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
from ibkr_deployment.engine import StrategyEngine

CONFIG = {
    "strategy_name": "BOLT_1h_returns_rsi_trend_short_harry_202609031656",
    "symbol": "BOLT",
    "interval": "1h",
    "feature": "returns",
    "model": "rsi",
    "buy_type": "trend_short",
    "length": 11,
    "entry_threshold": 20.0,
    "exit_threshold": 0.0,
    "client_id": 0,
    "tws_port": 7497,
    "tws_host": "127.0.0.1",
    "bar_size_setting": "1 hour",
    "duration_str": "2 D",
    "data_source": "redis",
    "order_mode": "dispatcher",
    "trade_mode": "SHORT",
    "sleep_seconds": 30,
    "max_position_size": 1,
    "paper_trading_mode": True,
    "sl_pct": 0.0,
    "tp_pct": 0.0,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.10116858957475897,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "Baseline",
    "backtest_optimized_sharpe": 1.278322125692845,
    "backtest_optimized_mdd": 0.08093487165980717,
    "backtest_optimized_annual_return": 0.1270120608637668,
    "backtest_optimized_calmar": 1.569311945012225,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 10,
    "__timestamp": "2026-09-03 16:56:31",
}

def transform(series, length):
    from ibkr_deployment.strategy_registry import get_transform
    return get_transform('rsi')(series, length)


def generate_signal(transformed, entry, exit_th):
    from ibkr_deployment.strategy_registry import get_signal
    return get_signal('trend_short')(transformed, entry, exit_th)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
