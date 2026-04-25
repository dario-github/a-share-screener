"""S0 市场门控测试。"""

import numpy as np
import pandas as pd

from gated_8.market_gate import (
    _light_from_hits,
    check_rule_1_trend,
    check_rule_2_drop,
    check_rule_3_hgt,
    check_rule_4_margin,
)


def _index(closes: list[float], start: str = "2026-01-01") -> pd.DataFrame:
    rng = pd.date_range(start, periods=len(closes), freq="B")
    return pd.DataFrame({"close": closes}, index=rng.strftime("%Y-%m-%d"))


def test_light_from_hits():
    assert _light_from_hits(0)[0] == "🟢"
    assert _light_from_hits(1)[0] == "🟡"
    assert _light_from_hits(2)[0] == "🟠"
    assert _light_from_hits(3)[0] == "🔴"
    assert _light_from_hits(4)[0] == "🔴"


def test_rule_1_trend_break():
    # 80 个递减点，今天必然 close < ma60
    closes = list(np.linspace(5000, 4000, 80))
    df = _index(closes)
    today = df.index[-1]
    hit, _ = check_rule_1_trend(df, today)
    assert hit is True


def test_rule_1_trend_intact():
    closes = list(np.linspace(4000, 5000, 80))
    df = _index(closes)
    today = df.index[-1]
    hit, _ = check_rule_1_trend(df, today)
    assert hit is False


def test_rule_2_drop_8pct():
    # 第 0 天 100，第 21 天 91，跌幅 = 9%
    closes = [100] * 21 + [91]
    df = _index(closes)
    today = df.index[-1]
    hit, _ = check_rule_2_drop(df, today)
    assert hit is True


def test_rule_2_no_drop():
    closes = [100] * 21 + [99]
    df = _index(closes)
    today = df.index[-1]
    hit, _ = check_rule_2_drop(df, today)
    assert hit is False


def test_rule_3_hgt_outflow():
    df = pd.DataFrame({"net_flow": [-1, -2, -3, -4, -5]})
    hit, _ = check_rule_3_hgt(df)
    assert hit is True


def test_rule_3_hgt_inflow():
    df = pd.DataFrame({"net_flow": [-1, 2, -3, -4, -5]})
    hit, _ = check_rule_3_hgt(df)
    assert hit is False


def test_rule_4_margin_decline():
    df = pd.DataFrame({"balance": [100] * 5 + [99] * 5})
    hit, _ = check_rule_4_margin(df)
    assert hit is True


def test_rule_4_margin_increase():
    df = pd.DataFrame({"balance": [100] * 5 + [101] * 5})
    hit, _ = check_rule_4_margin(df)
    assert hit is False
