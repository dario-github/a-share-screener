# S0 · 市场门控

> "不是每天都适合新开仓。" 在选股之前，先回答"今天能不能选"。

## 四条硬规则

| # | 规则 | 指标定义 | 命中条件 |
|---|------|---------|---------|
| 1 | 沪深300 趋势破坏 | 收盘 < MA60 **且** MA20 死叉 MA60 | ✅ 命中 |
| 2 | 中证全指近 20 日跌幅 > 8% | (close_t - close_{t-20}) / close_{t-20} | ≤ -8% |
| 3 | 北向资金连续 5 日净流出 | tushare `moneyflow_hsgt` 日频 | 连续 5 个交易日 net_flow < 0 |
| 4 | 两融余额连续下行 2 周 | tushare `margin` | 近 10 个交易日周均对比上上周均 |

> 规则 3 仅作用于开盘日。节假日跳过。

## 灯色判定

| 命中数 | 灯色 | 新增仓位上限 | 单票上限 | 含义 |
|--------|------|------------|---------|------|
| 0 | 🟢 绿 | 100% | 15% | 正常 |
| 1 | 🟡 黄 | 80% | 12% | 注意 |
| 2 | 🟠 橙 | 65% | 10% | 谨慎 |
| 3+ | 🔴 红 | 50% | 10% | 收缩 |

## 实现要点

1. **数据冷启动**：需要至少 60 个交易日的沪深300、中证全指历史 close
2. **北向资金 T+1 延迟**：当日北向数据通常次日才可用，门控判断可能滞后一天
3. **两融数据按周聚合**：日频数据噪音大，用周均规避
4. **灯色只影响仓位上限，不影响"选不选"**：红灯仍可做研究，只是控制仓位

## 常见争议与回应

**Q: 4 条规则选择理由？**
- 1 + 2 = 价格层面（中长期趋势 + 中期暴跌）
- 3 + 4 = 资金层面（外资 + 杠杆资金）
- 覆盖价格和资金两个层面，不单一依赖价格信号

**Q: 为什么不用美股映射或 VIX？**
- 不是不好，是"加更多就更主观"。这四条是能跑通过去 5 年 A 股的最小集合
- VIX 可作为辅助信号放在 S2 行业景气验证里（单一行业是否在恐慌中），不作为 S0 的灯色判定

**Q: 红灯期间能不能卖持仓？**
- S0 不管卖，只管"新增仓位上限"
- 卖由 S8 持仓复检和 S6 退出计划触发

## 伪代码

```python
def gated_s0(hs300_df, csi_all_df, hgt_df, margin_df, today):
    """
    Returns: (light, new_position_cap, single_stock_cap, hit_rules)
    """
    hits = []

    # Rule 1
    close = hs300_df.loc[today, 'close']
    ma20 = hs300_df['close'].rolling(20).mean().loc[today]
    ma60 = hs300_df['close'].rolling(60).mean().loc[today]
    if close < ma60 and ma20 < ma60:
        hits.append('trend_break')

    # Rule 2
    ret_20 = (csi_all_df.loc[today, 'close'] / csi_all_df.shift(20).loc[today, 'close']) - 1
    if ret_20 <= -0.08:
        hits.append('drop_8pct')

    # Rule 3
    recent_hgt = hgt_df.tail(5)['net_flow']
    if (recent_hgt < 0).all():
        hits.append('hgt_outflow_5d')

    # Rule 4
    this_week_avg = margin_df.tail(5)['balance'].mean()
    last_week_avg = margin_df.iloc[-10:-5]['balance'].mean()
    if this_week_avg < last_week_avg:
        hits.append('margin_decline_2w')

    n = len(hits)
    if n == 0:   return ('🟢', 1.00, 0.15, hits)
    if n == 1:   return ('🟡', 0.80, 0.12, hits)
    if n == 2:   return ('🟠', 0.65, 0.10, hits)
    return ('🔴', 0.50, 0.10, hits)
```

实际可跑实现见 `gated_8/market_gate.py`（仓库根目录的 Python 包）。
