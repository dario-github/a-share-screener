"""GATED-8 · 本体论驱动的 A 股选股研究框架（最小实现）。"""

from gated_8.market_gate import S0Verdict, check_market_gate
from gated_8.industry_filter import S1Result, filter_industries
from gated_8.stock_scoring import Score, evaluate_stock

__version__ = "0.1.0"
__all__ = [
    "S0Verdict",
    "check_market_gate",
    "S1Result",
    "filter_industries",
    "Score",
    "evaluate_stock",
]
