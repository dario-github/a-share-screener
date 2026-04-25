"""CLI 入口（占位实现）。

实际跑通需要 tushare token 和数据缓存。本模块给出 CLI 骨架，
具体的数据接入逻辑由用户根据自己的 tushare 订阅级别实现。
"""

from __future__ import annotations

import argparse
import sys
from datetime import date


def main() -> int:
    parser = argparse.ArgumentParser(prog="gated-8", description="GATED-8 选股研究 CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    s0 = sub.add_parser("s0", help="跑 S0 市场门控")
    s0.add_argument("--date", default=date.today().isoformat(), help="ISO YYYY-MM-DD")

    s1 = sub.add_parser("s1", help="跑 S1 行业筛选")
    s1.add_argument("--date", default=date.today().isoformat())
    s1.add_argument("--top-k", type=int, default=5)

    s4 = sub.add_parser("s4", help="跑 S4 五维评分")
    s4.add_argument("ticker", help="股票代码，如 600XXX")
    s4.add_argument("--date", default=date.today().isoformat())

    args = parser.parse_args()

    if args.cmd == "s0":
        print(f"[S0] {args.date}")
        print("提示：需要先按 README 配置 tushare token，并实现数据加载函数。")
        print("参见 examples/demo.py 完整示例。")
    elif args.cmd == "s1":
        print(f"[S1] {args.date} top-{args.top_k}")
    elif args.cmd == "s4":
        print(f"[S4] {args.ticker} {args.date}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
