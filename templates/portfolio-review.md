# 持仓周期性审计 · 模版（GATED-8 S8）

> 频率：每周至少一次；极端行情每日。复制为 `YYYY-MM-DD-portfolio-review.md`。

# 持仓审计 — GATED-8 框架 | $DATE

## 总评

$SUMMARY（一段话：当前组合状态、最大风险、本次审计触发因素）

---

## S0 复检：当前市场门控

| 红灯条件 | 状态 |
|----------|------|
| 沪深300 趋势破坏 | ✅/❌ |
| 中证全指 20 日跌幅 > 8% | ✅/❌ |
| 北向连续 5 日净流出 | ✅/❌ |
| 两融连续下行 2 周 | ✅/❌ |

**当前灯色**：🟢/🟡/🟠/🔴 → 仓位上限 $CAP%

---

## 持仓逐一审计

### $TICKER_A $NAME_A

| 维度 | 当前值 | 入仓时 | 变化 |
|------|-------|-------|------|
| S4 总分 | $SCORE | $INIT_SCORE | $DELTA |
| 行业景气 (A) | $A | $A_INIT | $DELTA |
| 基本面 (B) | $B | $B_INIT | $DELTA |
| 估值 (C) | $C | $C_INIT | $DELTA |
| 市场行为 (D) | $D | $D_INIT | $DELTA |
| 风险 (E) | $E | $E_INIT | $DELTA |

**入仓逻辑成立性**：✅ 成立 / ❌ 已被证伪
- 原买入逻辑：$ORIGINAL_LOGIC
- 当前状态：$CURRENT_STATUS
- 证伪变量监控：$FALSIFY_CHECK

**决策**：继续 / 减仓 X% / 清仓
**理由**：$REASON

---

### $TICKER_B $NAME_B

（同上结构）

---

## 整体风险

| 风险类别 | 状态 | 备注 |
|---------|------|------|
| 集中度（单票最大） | $TOP1% | $COMMENT |
| 行业集中度 | $TOP_INDUSTRY% | $COMMENT |
| 主题暴露 | $TOP_THEME% | $COMMENT |
| 与大盘 beta | $BETA | $COMMENT |
| 现金比例 | $CASH% | $COMMENT |

---

## 本次审计行动清单

- [ ] $ACTION_1
- [ ] $ACTION_2
- [ ] $ACTION_3

---

## 历史审计对比

| 日期 | 总分 ≥ 75 数量 | 仓位 | 重大决策 |
|------|--------------|------|---------|
| $DATE-1 | X/Y | XX% | $DECISION |
| $DATE-2 | X/Y | XX% | $DECISION |

*方法论：GATED-8 v3*
