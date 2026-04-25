"""S0 · 市场门控

四条硬规则判定灯色，灯色决定新增仓位上限和单票上限。
不影响"选不选"，只影响"敢加多少"。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

import pandas as pd

Light = Literal["🟢", "🟡", "🟠", "🔴"]


@dataclass
class S0Verdict:
    light: Light
    new_position_cap: float
    single_stock_cap: float
    hits: list[str] = field(default_factory=list)
    details: dict[str, str] = field(default_factory=dict)


def _light_from_hits(n: int) -> tuple[Light, float, float]:
    if n == 0:
        return ("🟢", 1.00, 0.15)
    if n == 1:
        return ("🟡", 0.80, 0.12)
    if n == 2:
        return ("🟠", 0.65, 0.10)
    return ("🔴", 0.50, 0.10)


def check_rule_1_trend(hs300_df: pd.DataFrame, today: str) -> tuple[bool, str]:
    """沪深 300 收盘 < MA60 且 MA20 死叉 MA60。"""
    df = hs300_df.copy()
    df["ma20"] = df["close"].rolling(20).mean()
    df["ma60"] = df["close"].rolling(60).mean()
    row = df.loc[today]
    hit = bool(row["close"] < row["ma60"] and row["ma20"] < row["ma60"])
    detail = f"close={row['close']:.2f} ma20={row['ma20']:.2f} ma60={row['ma60']:.2f}"
    return hit, detail


def check_rule_2_drop(csi_all_df: pd.DataFrame, today: str) -> tuple[bool, str]:
    """中证全指近 20 日跌幅 > 8%。"""
    today_close = csi_all_df.loc[today, "close"]
    past_close = csi_all_df.shift(20).loc[today, "close"]
    ret = (today_close / past_close) - 1
    hit = bool(ret <= -0.08)
    return hit, f"ret_20={ret:.2%}"


def check_rule_3_hgt(hgt_df: pd.DataFrame) -> tuple[bool, str]:
    """北向资金近 5 日全部净流出。

    hgt_df 必须按日期升序，最后 5 行 = 最近 5 日。
    """
    recent = hgt_df.tail(5)
    hit = bool((recent["net_flow"] < 0).all())
    return hit, f"recent_net_flow={recent['net_flow'].tolist()}"


def check_rule_4_margin(margin_df: pd.DataFrame) -> tuple[bool, str]:
    """两融余额连续下行 2 周（本周均 < 上周均）。

    margin_df 按日期升序，至少 10 行。
    """
    if len(margin_df) < 10:
        return False, "insufficient_data"
    this_week = margin_df.tail(5)["balance"].mean()
    last_week = margin_df.iloc[-10:-5]["balance"].mean()
    hit = bool(this_week < last_week)
    return hit, f"this_week_avg={this_week:.0f} last_week_avg={last_week:.0f}"


def check_market_gate(
    hs300_df: pd.DataFrame,
    csi_all_df: pd.DataFrame,
    hgt_df: pd.DataFrame,
    margin_df: pd.DataFrame,
    today: str,
) -> S0Verdict:
    """跑 S0 四条硬规则。

    Args:
        hs300_df: 沪深 300 指数日线，index=date(str), columns 至少含 close
        csi_all_df: 中证全指日线，结构同上
        hgt_df: 北向资金日频，按日期升序，columns 至少含 net_flow
        margin_df: 两融余额日频，按日期升序，columns 至少含 balance
        today: 'YYYY-MM-DD'

    Returns:
        S0Verdict: 灯色 + 仓位上限 + 命中规则
    """
    hits: list[str] = []
    details: dict[str, str] = {}

    rules = [
        ("trend_break", lambda: check_rule_1_trend(hs300_df, today)),
        ("drop_8pct", lambda: check_rule_2_drop(csi_all_df, today)),
        ("hgt_outflow_5d", lambda: check_rule_3_hgt(hgt_df)),
        ("margin_decline_2w", lambda: check_rule_4_margin(margin_df)),
    ]

    for name, fn in rules:
        try:
            hit, detail = fn()
        except Exception as e:
            hit, detail = False, f"error: {e}"
        details[name] = detail
        if hit:
            hits.append(name)

    light, pos_cap, stock_cap = _light_from_hits(len(hits))
    return S0Verdict(
        light=light,
        new_position_cap=pos_cap,
        single_stock_cap=stock_cap,
        hits=hits,
        details=details,
    )
