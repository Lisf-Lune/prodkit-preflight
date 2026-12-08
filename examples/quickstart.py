"""快速开始：把 examples/products.csv 导出为当前目录 report.md。

首次使用会先执行环境预检（启动协议）；出现 CONFLICT 时按 README
《故障支持流程》处理后重试。
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from prodkit.cli import main

if __name__ == "__main__":
    raise SystemExit(main([str(Path(__file__).parent / "products.csv"), "report.md"]))
