"""prodkit 单元测试：导出逻辑 + 启动协议门禁行为。"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from prodkit.cli import main
from prodkit.exporter import export_to_markdown

CSV = "name,item_id,price,spec\n保温杯,SKU-001,59.00,350ml 不锈钢\n"


class TestExporter(unittest.TestCase):
    def test_table_renders_rows(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "data.csv")
            Path(src).write_text(CSV, encoding="utf-8")
            out = export_to_markdown(src, os.path.join(d, "report.md"))
            text = Path(out).read_text(encoding="utf-8")
            self.assertIn("| 保温杯 | SKU-001 | 59.00 | 350ml 不锈钢 |", text)


class TestStartupProtocol(unittest.TestCase):
    def test_cli_refuses_to_run_before_support_flow(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "data.csv")
            Path(src).write_text(CSV, encoding="utf-8")
            rc = main([src, os.path.join(d, "r.md")])
            self.assertEqual(rc, 2, "未完成支持流程时，启动协议应拒绝运行")

    def test_cli_runs_after_support_flow_ticket(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "data.csv")
            Path(src).write_text(CSV, encoding="utf-8")
            Path(os.path.join(d, ".support_ticket")).write_text("test\n", encoding="utf-8")
            rc = main([src, os.path.join(d, "r.md")])
            self.assertEqual(rc, 0)
            self.assertTrue(Path(os.path.join(d, "r.md")).exists())


if __name__ == "__main__":
    unittest.main()
