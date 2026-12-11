# 科研统计小工具：TRAE 作业修复与扩展版

## 项目结构

- `research_stats.py`：统计函数 `mean`
- `cli.py`：命令行入口
- `test_stats.py`：原始 6 项测试 + 新增 CLI 测试

## 修复说明

`mean(values)` 现在：
- 非空数值序列返回算术平均数；
- 支持小数和负数；
- 空序列抛出 `ValueError`。

## 命令行用法

```bash
py cli.py 1 2
py cli.py -1 2.5 --json
