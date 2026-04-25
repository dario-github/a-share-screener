"""S1 · 行业筛选

从申万一级行业里过滤通过 3 条硬规则的行业：
1. 相对强度（行业 20 日 vs 沪深 300）
2. 拥挤度（行业 20 日 < 15%）
3. 资金流（北向资金近 5 日净流入）
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass
class S1Result:
    industry_name: str
    industry_code: str
    relative_strength: float
    crowding: float
    fund_flow_5d: float
    passed: bool
    reason: str = ""


def evaluate_industry(
    industry_close: pd.Series,
    hs300_close: pd.Series,
    industry_fund_flow: pd.Series,
    industry_name: str,
    industry_code: str,
    today: str,
    crowding_threshold: float = 0.15,
) -> S1Result:
    """对单个行业跑 S1 三条规则。

    Args:
        industry_close: 行业指数日线收盘，index=date(str)
        hs300_close: 沪深 300 收盘，index=date(str)
        industry_fund_flow: 行业资金流日频，index=date(str)，单位亿元
        industry_name: 行业名（如"电力设备"）
        industry_code: 行业代码（如"801880.SI"）
        today: 'YYYY-MM-DD'
    """
    ind_today = industry_close.loc[today]
    ind_20 = industry_close.shift(20).loc[today]
    ind_ret = (ind_today / ind_20) - 1

    hs_today = hs300_close.loc[today]
    hs_20 = hs300_close.shift(20).loc[today]
    hs_ret = (hs_today / hs_20) - 1

    relative_strength = ind_ret - hs_ret
    crowding = ind_ret
    fund_flow_5d = industry_fund_flow.tail(5).sum()

    rule_1 = relative_strength > 0
    rule_2 = abs(crowding) < crowding_threshold
    rule_3 = fund_flow_5d > 0

    passed = bool(rule_1 and rule_2 and rule_3)
    reasons = []
    if not rule_1:
        reasons.append(f"跑输大盘 {relative_strength:.2%}")
    if not rule_2:
        reasons.append(f"拥挤度过高 {crowding:.2%}")
    if not rule_3:
        reasons.append(f"近 5 日资金流出 {fund_flow_5d:.2f} 亿")
    reason = "；".join(reasons) if reasons else "通过"

    return S1Result(
        industry_name=industry_name,
        industry_code=industry_code,
        relative_strength=relative_strength,
        crowding=crowding,
        fund_flow_5d=fund_flow_5d,
        passed=passed,
        reason=reason,
    )


def filter_industries(
    industry_data: dict[str, dict],
    hs300_close: pd.Series,
    today: str,
    top_k: int | None = None,
) -> list[S1Result]:
    """批量跑 S1，返回通过的行业列表。

    Args:
        industry_data: {industry_code: {"name": str, "close": pd.Series, "fund_flow": pd.Series}}
        hs300_close: 沪深 300 收盘序列
        today: 'YYYY-MM-DD'
        top_k: 通过行业按相对强度排序后取前 K（None = 全部返回）
    """
    results = []
    for code, payload in industry_data.items():
        result = evaluate_industry(
            industry_close=payload["close"],
            hs300_close=hs300_close,
            industry_fund_flow=payload["fund_flow"],
            industry_name=payload["name"],
            industry_code=code,
            today=today,
        )
        results.append(result)

    passed = [r for r in results if r.passed]
    passed.sort(key=lambda r: r.relative_strength, reverse=True)
    if top_k is not None:
        passed = passed[:top_k]
    return passed
