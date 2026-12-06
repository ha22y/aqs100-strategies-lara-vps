"""ZETA 1d high ols mr  (gen 2026-10-18 22:57:09)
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
    "strategy_name": "ZETA_1d_high_ols_mr_harry_202610182257",
    "symbol": "ZETA",
    "interval": "1d",
    "feature": "high",
    "model": "ols",
    "buy_type": "mr",
    "length": 40,
    "entry_threshold": 2.0,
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
    "sl_pct": 0.06,
    "tp_pct": 0.055,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.049554919997895214,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 1.469056158925384,
    "backtest_optimized_mdd": 0.03964393599831617,
    "backtest_optimized_annual_return": 0.1316048482986445,
    "backtest_optimized_calmar": 3.319671596287367,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 10,
    "__timestamp": "2026-10-18 22:57:09",
}

def transform(series, length):
    from ibkr_deployment.strategy_registry import get_transform
    return get_transform('ols')(series, length)


def generate_signal(transformed, entry, exit_th):
    from ibkr_deployment.strategy_registry import get_signal
    return get_signal('mr')(transformed, entry, exit_th)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
