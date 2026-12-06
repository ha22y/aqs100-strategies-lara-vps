"""SI 1h volatility_20 maxabs_norm mr_reverse  (gen 2026-09-03 16:56:32)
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
    "strategy_name": "SI_1h_volatility_20_maxabs_norm_mr_reverse_harry_202609031656",
    "symbol": "SI",
    "interval": "1h",
    "feature": "volatility_20",
    "model": "maxabs_norm",
    "buy_type": "mr_reverse",
    "length": 50,
    "entry_threshold": -0.9999999999999998,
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
    "tp_pct": 0.0,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.19184016116468836,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "Baseline",
    "backtest_optimized_sharpe": 1.70433390062579,
    "backtest_optimized_mdd": 0.1534721289317507,
    "backtest_optimized_annual_return": 0.4312830840000587,
    "backtest_optimized_calmar": 2.810172029293026,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 10,
    "__timestamp": "2026-09-03 16:56:32",
}

def transform(series, length):
    from ibkr_deployment.strategy_registry import get_transform
    return get_transform('maxabs_norm')(series, length)


def generate_signal(transformed, entry, exit_th):
    from ibkr_deployment.strategy_registry import get_signal
    return get_signal('mr_reverse')(transformed, entry, exit_th)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
