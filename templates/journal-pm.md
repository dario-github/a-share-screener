# 盘后总结 · 模版

> 复制为 `YYYY-MM-DD-pm.md`，收盘后 30 分钟内填写。盘中临时操作可在本文件 "盘中小结" 段补记。

# 盘后总结 | $DATE 周X | $HEADLINE

> 🕒 $TIME CST | 数据源: $SOURCES

═════════

## 📊 收盘数据

### 大盘
- 上证: $CLOSE_SH ($CHG%) H$HIGH/L$LOW
- 深证: $CLOSE_SZ ($CHG%)
- 创业板: $CLOSE_GEM ($CHG%)

### 持仓收盘（按涨幅排序）

| 股票 | 收盘 | 昨收 | 涨跌% | 高/低 | 状态 | 备注 |
|------|------|------|-------|-------|------|------|
| $TICKER_A | $CLOSE | $PREV | $PCT% | $HIGH/$LOW | 🟢/🔴/⚠️/✅清仓 | $NOTE |

### 组合概览
- **日盈亏**: $PNL ($PCT%)
- **持仓变动**: X→Y 只
- **实现盈亏（清仓部分）**: $REALIZED
- **剩余浮盈/亏**: $UNREALIZED
- **现金回笼**: $CASH
- **仓位**: $POS%

═════════

## 🌗 盘中小结（如有临时操作）

- 11:30 前：$EVENT_AM
- 13:00 后：$EVENT_PM

═════════

## 🔄 预测验证（AM 预测 → 收盘验证）

| # | 预测 | 实际 | ✓/✗ | 偏差分析 |
|---|------|------|------|----------|
| P1 | $PREDICT | $ACTUAL | ✓/✗ | $REASON |

**准确率: X/6 (XX%)**

### 系统性错误归因
1. $ERROR_1
2. $ERROR_2

### 修正规则
- $RULE_UPDATE_1
- $RULE_UPDATE_2

═════════

## 📋 关键事件

### 1. $EVENT_TITLE_1
- $DETAIL
- 影响：$IMPACT

### 2. $EVENT_TITLE_2
- $DETAIL

═════════

## 🌐 明日关注

- 隔夜数据：$OVERNIGHT_DATA
- 明日预案：$NEXT_PLAN

*方法论：GATED-8 v3*
