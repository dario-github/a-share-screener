# GATED-8 · 本体论驱动的 A 股选股研究框架

> Personal research framework. Open-sourced for methodology sharing. **Not investment advice.**

A 股散户/个人研究者常见的痛点：
- 追热点 → 接盘；研究散乱在 Excel + 微信收藏；缺少"今天能不能选"的门控判断；事后复盘无结构。

**GATED-8** 是围绕这三个问题设计的本体论（Ontology）研究框架：
1. **Gated** — 不是每天都适合新开仓，先用 8 维硬指标判红绿灯
2. **8 Steps** — 从宏观门控 → 行业筛选 → 个股五维打分，每一步都有可反证的硬规则
3. **Ontology** — 全部 Markdown + 标准化模版，可回溯可追问可复盘

## Framework at a glance

| 步骤 | 名称 | 产出 |
|------|------|------|
| S0 | 市场门控 | 红/黄/绿 + 仓位上限 |
| S1 | 行业筛选（20 日相对强度 + 拥挤度） | 候选行业 |
| S2 | 行业景气验证（政策 / 催化 / 证伪变量） | 通过行业 |
| S3 | 个股硬过滤（市值 / PE / 流动性 / 质押） | 候选池 |
| S4 | 五维评分 ABCDE（百分制） | 分级标签 B+ / B / C / D |
| S5 | 推荐报告（一句话结论 + 10 块模版） | 可交付报告 |
| S6 | 买入/退出计划（分批 / 止损 / 止盈 / 时间止损） | 可执行指令 |
| S7 | 组合适配性审查（相关性 / 行业约束 / 主题暴露） | 入仓决策 |
| S8 | 持仓周期性复检（GATED-8 复审，仍在门内？） | 继续 / 减仓 / 清仓 |

## 目录

```
gated-8-research/
├── framework/
│   ├── gated-8.md            完整八步定义
│   ├── s0-market-gate.md     S0 市场门控四条硬规则详解
│   └── scoring-abcde.md      S3-S5 五维评分细则
├── templates/
│   ├── research-report.md    每日选股研究报告模版
│   ├── journal-am.md         盘前指南模版
│   ├── journal-midday.md     盘中小结模版
│   ├── journal-pm.md         盘后总结模版
│   └── portfolio-review.md   持仓周期性审计模版
├── examples/
│   └── sample-research.md    脱敏示例（$TICKER_A 占位）
├── DISCLAIMER.md             免责声明（必读）
└── LICENSE                   MIT
```

## 用法

1. Fork / Clone repo
2. 读 `framework/gated-8.md` 理解整体思路
3. 按 `templates/` 写自己的研究和日志
4. 每次新建研究前跑一次 S0 → 不在门内就别选

## 数据源约定（个人实践）

- 基础行情：Tushare Pro
- 宏观指标：申万行业指数 + 北向资金（tushare moneyflow_hsgt）+ 两融余额（tushare margin）
- 景气验证：web search（政策/研报/期货现货）
- 技术指标：tushare daily 手动计算 MA / RSI / MACD / BOLL
- 估值分位：3 年 PE / PB

**不捆绑任何数据供应商**，模版里留 data_source 字段，替换即可。

## Not Invented Here

本框架的构件都借鉴了已有方法论：
- **S0 市场门控** 思路来自事件驱动 CTA 的"仓位管理先于择股"
- **五维评分 ABCDE** 简化自 William O'Neil CAN SLIM + Fama-French 多因子
- **证伪点/退出计划** 取自 Soros 反身性框架的"明确证伪条件"

原创的部分是把这些散落的片段**用本体论骨架拼起来**，让研究可回溯、可反证、可积累。

## License

MIT. 方法论开放。**但请务必读 [DISCLAIMER.md](./DISCLAIMER.md)。**
