"""GOOGL 1d GLD_SLV_ratio robust_scaler trend_reverse_long  (gen 2026-12-11 14:36:36)
Launch via 05_alpha_launch_pad.py only (sets PYTHONPATH). v10 thin shell
(v9 + math-library thread caps).
"""
import os
# Cap math-library thread pools BEFORE numpy/numba load: uncapped, MKL/numba
# commit ~1.6 GB of untouched per-thread buffers per process on a many-core
# box (vs ~174 MB capped), exhausting the Windows commit limit at scale.
# setdefault so the launcher (05, THREAD_CAP_ENV) or an operator can override;
# this guards spawn paths that bypass the launcher (manual runs, other spawners).
for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
from ibkr_deployment.engine_v2 import StrategyEngine

CONFIG = {
    "strategy_name": "GOOGL_1d_GLD_SLV_ratio_robust_scaler_trend_reverse_long_harry_202612111436",
    "symbol": "GOOGL",
    "interval": "1d",
    "feature": "GLD_SLV_ratio",
    "model": "robust_scaler",
    "buy_type": "trend_reverse_long",
    "length": 110,
    "entry_threshold": 0.2,
    "exit_threshold": 0.0,
    "client_id": 0,
    "tws_port": 7497,
    "tws_host": "127.0.0.1",
    "bar_size_setting": "1 day",
    "duration_str": "5 D",
    "data_source": "redis",
    "order_mode": "dispatcher",
    "trade_mode": "LONG",
    "sleep_seconds": 60,
    "max_position_size": 1,
    "paper_trading_mode": True,
    "sl_pct": 0.0,
    "tp_pct": 0.0,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.381141100636371,
    "benchmarks": ['QQQ', 'XLK'],
    "ratio_pairs": [('GLD', 'SLV')],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "Baseline",
    "backtest_optimized_sharpe": 1.188455195254438,
    "backtest_optimized_mdd": 0.3049128805090968,
    "backtest_optimized_annual_return": 0.2394235896393143,
    "backtest_optimized_calmar": 0.7852196641859193,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 10,
    "__timestamp": "2026-12-11 14:36:36",
}

def transform(series, length):
    from ibkr_deployment.strategy_registry_v2 import get_transform
    return get_transform('robust_scaler')(series, length)


def generate_signal(transformed, entry, exit_th):
    from ibkr_deployment.strategy_registry_v2 import get_signal
    return get_signal('trend_reverse_long')(transformed, entry, exit_th)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
