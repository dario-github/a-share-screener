"""S4 个股评分测试。"""

import numpy as np
import pandas as pd

from gated_8.stock_scoring import score_b_fundamentals, score_c_valuation, score_d_market


def test_score_b_high_roe():
    total, breakdown = score_b_fundamentals(roe_ttm=18, ocf_ratio=1.2, net_debt_ratio=15)
    assert breakdown["B1_roe"].value == 9
    assert breakdown["B2_ocf"].value == 9
    assert breakdown["B3_balance"].value == 4
    assert total == 22


def test_score_b_low_roe():
    total, _ = score_b_fundamentals(roe_ttm=3, ocf_ratio=0.3, net_debt_ratio=60)
    assert total <= 5


def test_score_c_cheap_low_percentile():
    total, breakdown = score_c_valuation(
        pe_ttm=12,
        industry_pe_median=20,
        pe_3y_percentile=20,
        has_dividend_buffer=True,
    )
    assert breakdown["C1_relative"].value == 7
    assert breakdown["C2_percentile"].value == 7
    assert breakdown["C3_buffer"].value == 3
    assert total == 17


def test_score_c_expensive():
    total, _ = score_c_valuation(
        pe_ttm=80,
        industry_pe_median=20,
        pe_3y_percentile=95,
        has_dividend_buffer=False,
    )
    assert total <= 5


def test_score_d_uptrend():
    rng = pd.date_range("2026-01-01", periods=80, freq="B")
    closes = np.linspace(10, 20, 80)
    series = pd.Series(closes, index=rng.strftime("%Y-%m-%d"))
    hs300 = pd.Series(np.linspace(4000, 4050, 80), index=series.index)
    today = series.index[-1]
    total, _ = score_d_market(series, hs300, today)
    assert total >= 10
