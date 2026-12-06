"""DFTX 1h returns maxabs_norm trend_reverse  (gen 2026-09-03 16:56:31)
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
    "strategy_name": "DFTX_1h_returns_maxabs_norm_trend_reverse_harry_202609031656",
    "symbol": "DFTX",
    "interval": "1h",
    "feature": "returns",
    "model": "maxabs_norm",
    "buy_type": "trend_reverse",
    "length": 50,
    "entry_threshold": 0.3200000000000014,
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
    "tp_pct": 0.01,
    "tsl_pct": 0.005,
    "max_drawdown_pct": 0.0799963829659818,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "TSL/TP",
    "backtest_optimized_sharpe": 2.374416127793814,
    "backtest_optimized_mdd": 0.06399710637278544,
    "backtest_optimized_annual_return": 0.2452041012527302,
    "backtest_optimized_calmar": 3.831487314823385,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 10,
    "__timestamp": "2026-09-03 16:56:31",
}

def transform(series, length):
    from ibkr_deployment.strategy_registry import get_transform
    return get_transform('maxabs_norm')(series, length)


def generate_signal(transformed, entry, exit_th):
    from ibkr_deployment.strategy_registry import get_signal
    return get_signal('trend_reverse')(transformed, entry, exit_th)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
