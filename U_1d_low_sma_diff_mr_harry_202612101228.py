"""U 1d low sma_diff mr  (gen 2026-12-10 12:28:55)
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
    "strategy_name": "U_1d_low_sma_diff_mr_harry_202612101228",
    "symbol": "U",
    "interval": "1d",
    "feature": "low",
    "model": "sma_diff",
    "buy_type": "mr",
    "length": 75,
    "entry_threshold": -0.3999999999999986,
    "exit_threshold": 0.0,
    "client_id": 0,
    "tws_port": 7497,
    "tws_host": "127.0.0.1",
    "bar_size_setting": "1 day",
    "duration_str": "5 D",
    "data_source": "redis",
    "order_mode": "dispatcher",
    "trade_mode": "BOTH",
    "sleep_seconds": 60,
    "max_position_size": 1,
    "paper_trading_mode": True,
    "sl_pct": 0.0,
    "tp_pct": 0.27,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.21024699248147313,
    "benchmarks": ['SPY', 'QQQ'],
    "ratio_pairs": [],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 1.26666772404112,
    "backtest_optimized_mdd": 0.1681975939851785,
    "backtest_optimized_annual_return": 0.2791377990073988,
    "backtest_optimized_calmar": 1.659582592079148,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 10,
    "__timestamp": "2026-12-10 12:28:55",
}

def transform(series, length):
    from ibkr_deployment.strategy_registry_v2 import get_transform
    return get_transform('sma_diff')(series, length)


def generate_signal(transformed, entry, exit_th):
    from ibkr_deployment.strategy_registry_v2 import get_signal
    return get_signal('mr')(transformed, entry, exit_th)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
