"""GATED-8 完整调用示例（合成数据，可直接跑）。

不依赖 tushare token，用 numpy 生成合成数据演示 API 用法。
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from gated_8 import (
    check_market_gate,
    evaluate_stock,
    filter_industries,
)


def synth_index(start: str = "2026-01-01", days: int = 80, base: float = 4000) -> pd.DataFrame:
    rng = pd.date_range(start, periods=days, freq="B")
    rng_idx = rng.strftime("%Y-%m-%d")
    rs = np.random.RandomState(42)
    returns = rs.normal(0, 0.012, size=days)
    closes = base * np.exp(np.cumsum(returns))
    return pd.DataFrame({"close": closes}, index=rng_idx)


def synth_hgt(days: int = 30) -> pd.DataFrame:
    rng = pd.date_range("2026-03-01", periods=days, freq="B")
    rs = np.random.RandomState(1)
    return pd.DataFrame(
        {"net_flow": rs.normal(5, 30, size=days)},
        index=rng.strftime("%Y-%m-%d"),
    )


def synth_margin(days: int = 30) -> pd.DataFrame:
    rng = pd.date_range("2026-03-01", periods=days, freq="B")
    rs = np.random.RandomState(2)
    base = np.linspace(26500, 26300, days)
    return pd.DataFrame(
        {"balance": base + rs.normal(0, 50, size=days)},
        index=rng.strftime("%Y-%m-%d"),
    )


def main() -> None:
    print("=" * 60)
    print("GATED-8 Demo — 全合成数据")
    print("=" * 60)

    # 准备数据
    hs300 = synth_index(base=4400)
    csi_all = synth_index(base=5800)
    hgt = synth_hgt()
    margin = synth_margin()

    today = hs300.index[-1]

    # === S0 市场门控 ===
    print(f"\n[S0] today = {today}")
    verdict = check_market_gate(hs300, csi_all, hgt, margin, today)
    print(f"灯色: {verdict.light}")
    print(f"新增仓位上限: {verdict.new_position_cap:.0%}")
    print(f"单票上限: {verdict.single_stock_cap:.0%}")
    print(f"命中规则: {verdict.hits}")
    print(f"详情: {verdict.details}")

    # === S1 行业筛选 ===
    print(f"\n[S1] 行业筛选")
    industry_data = {
        "801880.SI": {
            "name": "电力设备",
            "close": synth_index(base=2800)["close"],
            "fund_flow": pd.Series(np.random.RandomState(3).normal(2, 5, 30)),
        },
        "801010.SI": {
            "name": "农林牧渔",
            "close": synth_index(base=3500)["close"],
            "fund_flow": pd.Series(np.random.RandomState(4).normal(-1, 4, 30)),
        },
    }
    passed_industries = filter_industries(industry_data, hs300["close"], today)
    for r in passed_industries:
        print(f"  {r.industry_name}: 相对强度 {r.relative_strength:.2%}, "
              f"拥挤度 {r.crowding:.2%}, 资金流 {r.fund_flow_5d:.1f} 亿")

    # === S4 个股评分 ===
    print(f"\n[S4] 个股评分（合成）")
    stock_close = synth_index(base=50)["close"]
    score = evaluate_stock(
        ticker="$TICKER_DEMO",
        fundamentals={
            "roe_ttm": 13.5,
            "ocf_ratio": 0.85,
            "net_debt_ratio": 25.0,
        },
        valuation={
            "pe_ttm": 22.5,
            "industry_pe_median": 24.0,
            "pe_3y_percentile": 55.0,
            "has_dividend_buffer": True,
        },
        price_data={
            "close_series": stock_close,
            "hs300_close": hs300["close"],
            "today": today,
        },
        # 主观维度由分析师填
        subjective_a={"score": 21, "breakdown": {}},
        subjective_e={"score": 11, "breakdown": {}},
    )
    print(f"  {score.ticker}")
    print(f"  A={score.score_a} B={score.score_b} C={score.score_c} "
          f"D={score.score_d} E={score.score_e}")
    print(f"  总分 {score.total} → 等级 {score.grade}")
    print("  明细:")
    for k, v in score.breakdown.items():
        print(f"    {k}: {v.value} — {v.reason}")


if __name__ == "__main__":
    main()
