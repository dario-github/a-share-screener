"""S4 · 五维评分 ABCDE（百分制）

A 行业景气与催化（25）— 主观为主，需要分析师输入
B 基本面与盈利质量（25）— 客观为主，可从 ROE/OCF/负债率自动算
C 估值与安全边际（20）— 客观为主，PE 行业相对 + 历史分位 + 安全垫
D 市场行为确认（15）— 客观，趋势 + 相对强度 + 量价
E 风险与证伪清晰度（15）— 主观为主，需要分析师写

本模块对客观维度（B / C / D 大部分）提供自动打分；
主观维度（A / E）只提供 dataclass 字段，由分析师填入。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

import numpy as np
import pandas as pd

Grade = Literal["A", "B", "C", "D"]


@dataclass
class SubScore:
    value: int
    reason: str


@dataclass
class Score:
    ticker: str
    score_a: int = 0  # 行业景气（主观）
    score_b: int = 0  # 基本面（自动）
    score_c: int = 0  # 估值（自动）
    score_d: int = 0  # 市场行为（自动）
    score_e: int = 0  # 风险（主观）
    breakdown: dict[str, SubScore] = field(default_factory=dict)

    @property
    def total(self) -> int:
        return self.score_a + self.score_b + self.score_c + self.score_d + self.score_e

    @property
    def grade(self) -> Grade:
        t = self.total
        if t >= 85:
            return "A"
        if t >= 75:
            return "B"
        if t >= 65:
            return "C"
        return "D"


def score_b_fundamentals(roe_ttm: float, ocf_ratio: float, net_debt_ratio: float) -> tuple[int, dict]:
    """B 维度自动打分。

    Args:
        roe_ttm: 滚动 12 个月 ROE，百分比（如 15 = 15%）
        ocf_ratio: 经营现金流 / 净利润
        net_debt_ratio: 净负债率（百分比）
    """
    # B1 ROE / ROIC (10)
    if roe_ttm >= 15:
        b1 = 9
    elif roe_ttm >= 10:
        b1 = 7
    elif roe_ttm >= 5:
        b1 = 4
    else:
        b1 = 1

    # B2 经营现金流 (10)
    if ocf_ratio >= 1:
        b2 = 9
    elif ocf_ratio >= 0.5:
        b2 = 6
    else:
        b2 = 3

    # B3 资产负债表 (5)
    if net_debt_ratio < 30:
        b3 = 4
    elif net_debt_ratio < 50:
        b3 = 2
    else:
        b3 = 1

    total = b1 + b2 + b3
    breakdown = {
        "B1_roe": SubScore(b1, f"ROE_TTM={roe_ttm:.1f}%"),
        "B2_ocf": SubScore(b2, f"OCF/NI={ocf_ratio:.2f}"),
        "B3_balance": SubScore(b3, f"净负债率={net_debt_ratio:.1f}%"),
    }
    return total, breakdown


def score_c_valuation(
    pe_ttm: float,
    industry_pe_median: float,
    pe_3y_percentile: float,
    has_dividend_buffer: bool,
) -> tuple[int, dict]:
    """C 维度自动打分。

    Args:
        pe_ttm: 当前 PE
        industry_pe_median: 行业 PE 中位数
        pe_3y_percentile: 3 年 PE 分位（0-100）
        has_dividend_buffer: 是否有高股息/央企/净现金等下行托底
    """
    # C1 相对行业 (8)
    rel = (pe_ttm - industry_pe_median) / industry_pe_median
    if rel <= -0.2:
        c1 = 7
    elif abs(rel) < 0.1:
        c1 = 4
    else:
        c1 = 1

    # C2 历史分位 (8)
    if pe_3y_percentile < 30:
        c2 = 7
    elif pe_3y_percentile < 70:
        c2 = 4
    else:
        c2 = 1

    # C3 下行可控 (4)
    c3 = 3 if has_dividend_buffer else 1

    total = c1 + c2 + c3
    breakdown = {
        "C1_relative": SubScore(c1, f"PE={pe_ttm:.1f} vs 行业中位 {industry_pe_median:.1f}"),
        "C2_percentile": SubScore(c2, f"3 年分位 {pe_3y_percentile:.0f}%"),
        "C3_buffer": SubScore(c3, "有下行托底" if has_dividend_buffer else "无明显托底"),
    }
    return total, breakdown


def score_d_market(close_series: pd.Series, hs300_close: pd.Series, today: str) -> tuple[int, dict]:
    """D 维度自动打分（趋势 + 相对强度 + 量价 RSI）。"""
    df = pd.DataFrame({"close": close_series}).copy()
    for n in (5, 10, 20, 60):
        df[f"ma{n}"] = df["close"].rolling(n).mean()
    row = df.loc[today]

    # D1 趋势 (5)
    above = sum(row["close"] >= row[f"ma{n}"] for n in (5, 10, 20, 60))
    if above == 4:
        d1 = 5
    elif above >= 2:
        d1 = 3
    else:
        d1 = 1

    # D2 相对强度 (5)
    ind_ret = (row["close"] / df["close"].shift(20).loc[today]) - 1
    hs_today = hs300_close.loc[today]
    hs_20 = hs300_close.shift(20).loc[today]
    hs_ret = (hs_today / hs_20) - 1
    rs_diff = ind_ret - hs_ret
    if rs_diff > 0.10:
        d2 = 5
    elif rs_diff > 0:
        d2 = 3
    else:
        d2 = 1

    # D3 量价（用 RSI 近似）(5)
    delta = df["close"].diff()
    gain = delta.where(delta > 0, 0).rolling(14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
    rs = gain / loss.replace(0, np.nan)
    rsi = (100 - 100 / (1 + rs)).loc[today]
    if 40 <= rsi <= 70:
        d3 = 4
    else:
        d3 = 2

    total = d1 + d2 + d3
    breakdown = {
        "D1_trend": SubScore(d1, f"站稳均线数 {above}/4"),
        "D2_relative_strength": SubScore(d2, f"个股 vs 沪深 300: {rs_diff:.2%}"),
        "D3_volume_price": SubScore(d3, f"RSI={rsi:.1f}"),
    }
    return total, breakdown


def evaluate_stock(
    ticker: str,
    fundamentals: dict,
    valuation: dict,
    price_data: dict,
    subjective_a: dict | None = None,
    subjective_e: dict | None = None,
) -> Score:
    """跑 S4 五维评分。

    Args:
        ticker: 股票代码
        fundamentals: {"roe_ttm": float, "ocf_ratio": float, "net_debt_ratio": float}
        valuation: {"pe_ttm", "industry_pe_median", "pe_3y_percentile", "has_dividend_buffer"}
        price_data: {"close_series": pd.Series, "hs300_close": pd.Series, "today": str}
        subjective_a: 分析师主观打分 {"score": int 0-25, "breakdown": {...}}
        subjective_e: 分析师主观打分 {"score": int 0-15, "breakdown": {...}}
    """
    score_b, b_breakdown = score_b_fundamentals(**fundamentals)
    score_c, c_breakdown = score_c_valuation(**valuation)
    score_d, d_breakdown = score_d_market(**price_data)

    score_a = (subjective_a or {}).get("score", 0)
    score_e = (subjective_e or {}).get("score", 0)

    breakdown = {**b_breakdown, **c_breakdown, **d_breakdown}
    if subjective_a:
        for k, v in (subjective_a.get("breakdown") or {}).items():
            breakdown[k] = v if isinstance(v, SubScore) else SubScore(v["value"], v["reason"])
    if subjective_e:
        for k, v in (subjective_e.get("breakdown") or {}).items():
            breakdown[k] = v if isinstance(v, SubScore) else SubScore(v["value"], v["reason"])

    return Score(
        ticker=ticker,
        score_a=score_a,
        score_b=score_b,
        score_c=score_c,
        score_d=score_d,
        score_e=score_e,
        breakdown=breakdown,
    )
