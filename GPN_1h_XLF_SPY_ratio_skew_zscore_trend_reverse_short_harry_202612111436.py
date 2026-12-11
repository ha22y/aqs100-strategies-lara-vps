"""GPN 1h XLF_SPY_ratio skew_zscore trend_reverse_short  (gen 2026-12-11 14:36:15)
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
    "strategy_name": "GPN_1h_XLF_SPY_ratio_skew_zscore_trend_reverse_short_harry_202612111436",
    "symbol": "GPN",
    "interval": "1h",
    "feature": "XLF_SPY_ratio",
    "model": "skew_zscore",
    "buy_type": "trend_reverse_short",
    "length": 30,
    "entry_threshold": -1.5,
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
    "sl_pct": 0.055,
    "tp_pct": 0.065,
    "tsl_pct": 0.0,
    "max_drawdown_pct": 0.14980078142352612,
    "benchmarks": ['XLF', 'SPY'],
    "ratio_pairs": [('XLF', 'SPY')],
    "rolling_window": 20,
    "has_vix": False,
    "state_dir": __import__("os").path.dirname(__import__("os").path.abspath(__file__)),
    "backtest_selected_approach": "SL/TP",
    "backtest_optimized_sharpe": 2.427793864535553,
    "backtest_optimized_mdd": 0.1198406251388209,
    "backtest_optimized_annual_return": 0.4892658598269313,
    "backtest_optimized_calmar": 4.082637747092657,
    "__generated_by": "04_generate_deployment_codes_v2",
    "__version": 10,
    "__timestamp": "2026-12-11 14:36:15",
}

def transform(series, length):
    from ibkr_deployment.strategy_registry_v2 import get_transform
    return get_transform('skew_zscore')(series, length)


def generate_signal(transformed, entry, exit_th):
    from ibkr_deployment.strategy_registry_v2 import get_signal
    return get_signal('trend_reverse_short')(transformed, entry, exit_th)


if __name__ == "__main__":
    StrategyEngine(CONFIG, transform, generate_signal).run()
