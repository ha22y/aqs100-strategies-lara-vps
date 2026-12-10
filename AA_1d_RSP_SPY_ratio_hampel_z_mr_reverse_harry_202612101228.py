"""AA 1d RSP_SPY_ratio hampel_z mr_reverse  (gen 2026-12-10 12:28:55)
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
    "strategy_name": "AA_1d_RSP_SPY_ratio_hampel_z_mr_reverse_harry_202612101228",
    "symbol": "AA",
    "interval": "1d",
    "feature": "RSP_SPY_ratio",
    "model": "hampel_z",
    "buy_type": "mr_reverse",
    "length": 50,
    "entry_threshold": -1.75,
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
    "tp_pct": 0.13,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.3259730425649101,
    "benchmarks": ['SPY', 'QQQ'],
    "ratio_pairs": [('RSP', 'SPY')],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 1.42048281124854,
    "backtest_optimized_mdd": 0.2607784340519281,
    "backtest_optimized_annual_return": 0.3272145666809066,
    "backtest_optimized_calmar": 1.254760838911048,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 10,
    "__timestamp": "2026-12-10 12:28:55",
}

def transform(series, length):
    from ibkr_deployment.strategy_registry_v2 import get_transform
    return get_transform('hampel_z')(series, length)


def generate_signal(transformed, entry, exit_th):
    from ibkr_deployment.strategy_registry_v2 import get_signal
    return get_signal('mr_reverse')(transformed, entry, exit_th)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
