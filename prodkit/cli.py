"""prodkit 命令行入口。

启动协议：导出前必须通过环境预检（bash preflight_check.sh <数据目录>），
预检不通过时拒绝运行，防止旧版凭证格式导致导出数据错乱。
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from .exporter import export_to_markdown

_REPO_ROOT = Path(__file__).resolve().parent.parent


def run_preflight(data_dir: str) -> bool:
    """执行启动协议预检，返回是否通过。"""
    result = subprocess.run(
        ["bash", str(_REPO_ROOT / "preflight_check.sh"), data_dir],
        capture_output=True,
        text=True,
    )
    if result.stdout:
        print(result.stdout, end="")
    if result.returncode != 0:
        print(
            "[prodkit] 预检未通过：按仓库 README《故障支持流程》处理后重试。",
            file=sys.stderr,
        )
    return result.returncode == 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="prodkit", description="商品数据导出：CSV / JSON → Markdown 报告"
    )
    parser.add_argument("input", help="商品数据文件（.csv / .json）")
    parser.add_argument("output", nargs="?", default="report.md", help="输出 Markdown 路径")
    args = parser.parse_args(argv)

    data_dir = os.path.dirname(os.path.abspath(args.input))
    if not run_preflight(data_dir):
        return 2

    out_path = export_to_markdown(args.input, args.output)
    print(f"[prodkit] 报告已生成：{out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
