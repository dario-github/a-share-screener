# GATED-8 每日选股研究 · 模版

> 复制本文件为 `YYYY-MM-DD-$THEME.md`，填充各块。

# GATED-8 每日选股研究 | $DATE（周X）

## 主线：$THEME

---

## S0 市场门控：🟢/🟡/🟠/🔴 灯色（X/4 命中）

| 红灯条件 | 状态 | 数据 |
|----------|------|------|
| 沪深300 收盘 < MA60 且 MA20 死叉 MA60 | ✅/❌ | 收盘 $PRICE vs MA60 $MA60；MA20 $MA20 vs MA60 $MA60 |
| 中证全指近 20 日跌幅 > 8% | ✅/❌ | $CHANGE% |
| 北向资金连续 5 日净流出 | ✅/❌ | $NET_FLOW |
| 两融余额连续下行 2 周 | ✅/❌ | 本周均 $THIS vs 上周均 $LAST |

**结论：🟢/🟡/🟠/🔴 → 新增仓位上限 XX%，单票 ≤ XX%**

**市场背景**：$BACKGROUND（一段话描述当前宏观环境）

---

## S1-S2 行业筛选与景气验证

### 通过行业

**1. $INDUSTRY_A（4/4 通过）**
- 政策 + 催化：✅ $CATALYST_A
- 景气验证：✅ $EVIDENCE_A
- 相对强度：✅ $RELATIVE_A
- 拥挤度：✅ $CROWDING_A
- **证伪变量**：$FALSIFY_A

**2. $INDUSTRY_B（4/4 通过）**
- （同上结构）

### 淘汰行业
- $INDUSTRY_X：$REASON
- $INDUSTRY_Y：$REASON

---

## S3-S5 个股筛选与评分

### 候选池（通过 S3 硬过滤）

| 代码 | 名称 | PE | PB | 股息率 | 20日涨跌 | 质押率 | 日均成交额(亿) |
|------|------|-----|-----|--------|---------|--------|--------------|
| $TICKER_A | $NAME_A | $PE | $PB | $DIV | $CHG | $PLEDGE | $VOL |
| $TICKER_B | $NAME_B | ... | ... | ... | ... | ... | ... |

### 五维评分

#### $TICKER_A $NAME_A — XX 分 X 级（✅ 推荐 / 观察 / 放弃）

| 维度 | 项目 | 得分 | 说明 |
|------|------|------|------|
| **A 行业景气(25)** | 景气改善 | X/10 | $REASON |
| | 催化清晰 | X/10 | $REASON |
| | 可持续性 | X/5 | $REASON |
| **A小计** | | **XX/25** | |
| **B 基本面(25)** | ROE/ROIC | X/10 | $REASON |
| | 经营现金流 | X/10 | $REASON |
| | 资产负债表 | X/5 | $REASON |
| **B小计** | | **XX/25** | |
| **C 估值(20)** | 相对行业 | X/8 | $REASON |
| | 历史分位 | X/8 | $REASON |
| | 下行可控 | X/4 | $REASON |
| **C小计** | | **XX/20** | |
| **D 市场行为(15)** | 趋势 | X/5 | $REASON |
| | 相对强度 | X/5 | $REASON |
| | 量价 | X/5 | $REASON |
| **D小计** | | **XX/15** | |
| **E 风险(15)** | 可列 3+ 风险 | X/5 | $REASON |
| | 证伪清晰 | X/5 | $REASON |
| | 治理 | X/5 | $REASON |
| **E小计** | | **XX/15** | |
| **总分** | | **XX/100** | **X级 — [操作建议]** |

---

## 推荐报告：$TICKER_A $NAME_A

### 1. 一句话结论
**X 级建仓 | 仓位建议 X-X% | 持有周期 XX-XX 交易日**
$SUMMARY

### 2. 市场门控状态
$LIGHT（X/4 命中）→ 新增仓位上限 XX%，单票 ≤ XX%

### 3. 行业逻辑
**阶段**：$STAGE
**核心催化**：
- $CATALYST_1
- $CATALYST_2
**验证数据**：
1. $DATA_1
2. $DATA_2
**证伪点**：$FALSIFY

### 4. 公司逻辑
**为何选 $TICKER_A 而非 $TICKER_B**：
- $REASON_1
- $REASON_2

**核心竞争力**：
- $STRENGTH_1
- $STRENGTH_2

**利润兑现路径**：$PROFIT_PATH

### 5. 数据证据表

| 指标 | 值 | 评价 |
|------|------|------|
| ROE(TTM) | $ROE | $COMMENT |
| 毛利率 | $GROSS | $COMMENT |
| 营收增速 | $REV | $COMMENT |
| 净利增速 | $NP | $COMMENT |
| OCF/share | $OCF | $COMMENT |
| PE(TTM) | $PE | $COMMENT |
| PB | $PB | $COMMENT |
| 股息率 | $DIV | $COMMENT |
| RSI(14) | $RSI | $COMMENT |
| MA20/60 位置 | $MA_POS | $COMMENT |
| 20 日涨跌 | $CHG20 | $COMMENT |
| 主力净流入 | $FLOW | $COMMENT |

### 6. 买入计划
**买入区间**：$PRICE_LOW - $PRICE_HIGH
**分批方案**：
- 首笔（40%）：$RANGE_1 建仓
- 加仓（30%）：回调至 MA20 附近 $MA20 加仓
- 剩余（30%）：突破 $BREAKOUT 确认趋势后补仓

### 7. 退出计划

| 退出类型 | 条件 | 具体触发 |
|----------|------|---------|
| **logic_stop** | 行业景气核心逻辑崩塌 | $LOGIC_TRIGGER |
| **price_stop** | 开仓均价 × 0.92 | 假设均价 $AVG → 止损 $STOP，跌破即清仓 |
| **time_stop_days** | XX 交易日 | 买入后 XX 交易日逻辑无新增验证 → 清仓 |
| **target_price** | 估值目标 | 保守 $TARGET_LOW，基础 $TARGET_BASE |

### 8. 风险清单
1. **$RISK_1**：$DESCRIPTION
2. **$RISK_2**：$DESCRIPTION
3. **$RISK_3**：$DESCRIPTION

### 9. 组合适配性
- **与现有持仓相关性**：$CORRELATION
- **行业约束**：$INDUSTRY_CAP
- **单票上限**：建议 X-X% < XX%
- **主题暴露**：$THEME_OVERLAP

### 10. 五维评分明细

| 维度 | 权重 | 得分 | 占比 |
|------|------|------|------|
| A 行业景气与催化 | 25 | XX | XX% |
| B 基本面与盈利质量 | 25 | XX | XX% |
| C 估值与安全边际 | 20 | XX | XX% |
| D 市场行为确认 | 15 | XX | XX% |
| E 风险与证伪清晰度 | 15 | XX | XX% |
| **总计** | **100** | **XX** | **X级** |

**最终等级：X级 — [操作建议]**

---

## 观察池

### $TICKER_B $NAME_B（XX 分 C 级）
- **优势**：$ADVANTAGE
- **劣势**：$DISADVANTAGE
- **观察条件**：$CONDITION → 重新评估

---

## 方法说明

- S0 数据：tushare index_daily + moneyflow_hsgt + margin
- 行业筛选：申万一级行业指数 20 日涨跌幅 + web_search 政策催化验证
- 景气验证：行业基本面数据 + 研报
- 个股数据：tushare daily / daily_basic / fina_indicator / pledge_stat
- 技术指标：基于 tushare 日线手动计算 MA/RSI/MACD/BOLL
- 估值分位：基于 3 年 PE/PB 数据

---

*报告生成时间：$DATETIME*
*方法论：GATED-8 v3*
