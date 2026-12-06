"""AIPO 1h volume_ma_ratio exp_zscore trend_reverse_short  (gen 2026-10-11 20:57:55)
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
    "strategy_name": "AIPO_1h_volume_ma_ratio_exp_zscore_trend_reverse_short_harry_202610112057",
    "symbol": "AIPO",
    "interval": "1h",
    "feature": "volume_ma_ratio",
    "model": "exp_zscore",
    "buy_type": "trend_reverse_short",
    "length": 20,
    "entry_threshold": -1.0,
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
    "sl_pct": 0.04,
    "tp_pct": 0.03,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.06993790255306498,
    "benchmarks": ['SPY', 'QQQ'],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 1.311384146439135,
    "backtest_optimized_mdd": 0.05595032204245198,
    "backtest_optimized_annual_return": 0.1407831485707808,
    "backtest_optimized_calmar": 2.516216948026901,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 10,
    "__timestamp": "2026-10-11 20:57:55",
}

def transform(series, length):
    from ibkr_deployment.strategy_registry import get_transform
    return get_transform('exp_zscore')(series, length)


def generate_signal(transformed, entry, exit_th):
    from ibkr_deployment.strategy_registry import get_signal
    return get_signal('trend_reverse_short')(transformed, entry, exit_th)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
