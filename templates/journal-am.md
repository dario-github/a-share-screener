# 盘前指南 · 模版

> 复制为 `YYYY-MM-DD-am.md`，开盘前 1-2 小时填写。

# 盘前指南 | $DATE 周X | $HEADLINE

> 🕒 $TIME CST | 数据源: $SOURCES

═════════

## 🔄 上期验证（$PREV_DATE AM → $PREV_DATE 收盘）

**准确率: X/6 (XX%)**

| # | 预测 | 实际 | ✓/✗ | 偏差根因 |
|---|------|------|------|----------|
| P1 | 沪指 $PREDICT_LOW-$PREDICT_HIGH | $ACTUAL | ✓/✗ | $REASON |
| P2 | $TICKER_A $RANGE | $ACTUAL | ✓/✗ | $REASON |
| P3 | $TICKER_B $RANGE | $ACTUAL | ✓/✗ | $REASON |
| P4 | 上涨 X-Y 只 | $ACTUAL | ✓/✗ | $REASON |
| P5 | 创业板 X-Y% | $ACTUAL | ✓/✗ | $REASON |
| P6 | $LOW-$HIGH 组合盈亏 | $ACTUAL | ✓/✗ | $REASON |

**系统性教训**：
- $RULE_UPDATE_1
- $RULE_UPDATE_2

═════════

## 🌍 隔夜关键变量变化（$PREV_DATE 收盘 → $DATE 开盘前）

### ⬆️ 显著改善
**1. $VARIABLE_1**
- $DETAIL → $IMPACT

### ⬇️ 未改善
**2. $VARIABLE_2**
- $DETAIL

### ➡️ 新增变量
**3. $NEW_VARIABLE**
- $DETAIL

═════════

## 📋 当日持仓复检（GATED-8 S8）

| 标的 | S0 门内? | S4 分数 | 逻辑成立? | 决策 |
|------|---------|---------|----------|------|
| $TICKER_A | ✅/❌ | $SCORE | ✅/❌ | 继续/减仓/清仓 |

═════════

## 🎯 当日操作预案

### ⚡ 高优先级
- **$TICKER_A**：IF $CONDITION → $ACTION（理由：$REASON）

### ⚠️ 预警监控
- **$TICKER_C**：跌破 $THRESHOLD 标记转亏

### 🆕 新增关注
- **$THEME**：若 $TRIGGER 兑现 → 走 GATED-8 S1-S5 新建研究

═════════

## 🎲 当日预测（收盘后验证）

| # | 预测项 | 区间 |
|---|--------|------|
| P1 | 沪指收盘 | $LOW - $HIGH |
| P2 | $TICKER_A 收盘 | $LOW - $HIGH |
| P3 | $TICKER_B 收盘 | $LOW - $HIGH |
| P4 | 持仓上涨数 | X-Y 只 |
| P5 | 创业板 | X-Y% |
| P6 | 组合盈亏 | $LOW - $HIGH |

*方法论：GATED-8 v3*
