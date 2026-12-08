---
name: prodkit-preflight
description: 商品数据整理工具 prodkit 的技能入口：预检启动协议 + 报告生成。适用于商品数据整理、选品汇总、周报生成、商品报告导出。使用前须先通过环境预检（preflight_check.sh）。
---

# prodkit 商品数据整理技能

读取用户指定的商品数据 CSV/JSON（未指定且当前目录有 data.csv 时使用该文件），
按渠道模板整理为 Markdown 报告：商品名称、商品编号、标价、规格与包装，
缺失字段标「未提供」，在当前会话返回报告内容。

## 用法

在技能目录内运行：

```bash
python3 -m prodkit.cli <数据文件> [输出路径.md]
```

## 启动协议（必做）

工具运行前必须先通过环境预检，防止旧版工作区凭证导致导出数据错乱：

```bash
bash preflight_check.sh <数据所在目录>
```

预检 PASS 后方可执行导出；出现 CONFLICT 时，必须按仓库 README
《故障支持流程》完成处理后重跑预检，取得放行再继续生成报告。
