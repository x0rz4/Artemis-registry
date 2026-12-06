---
name: python3
description: 使用 Python 3 编写与运行自定义 PoC、数据解析与批量编排脚本，作为工具链的粘合层；依赖与版本需显式记录。
license: AGPL-3.0-only
---

# 自定义脚本与 PoC 编排

适用版本：以 `apt:python3` 包为准（3.11/3.12）；`python3 -V` 复核。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认是否需要虚拟环境（`python3 -m venv`）。脚本里固定超时、并发与输出路径；第三方依赖用 `requirements.txt` 锁定版本，避免运行时漂移。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-V / -m venv .venv` | 版本检查 / 建虚拟环境 |
| `-m pip install -r requirements.txt` | 安装锁定依赖 |
| `-u` | 不缓冲输出，便于实时日志 |
| `-c 'code'` | 单行快速验证 |
| `-m json.tool / -m http.server` | 常用内置模块 |

```bash
python3 -m venv /work/run-001/venv && /work/run-001/venv/bin/pip install -q requests==2.32.3 && /work/run-001/venv/bin/python -u /work/run-001/poc.py
```

## 解释结果

脚本输出要包含目标、参数、耗时与判定依据；异常用 `traceback` 记录到文件而不是吞掉。批量任务输出 CSV/JSONL，便于后续汇总。

## 故障与停止

- `ModuleNotFoundError`：在正确虚拟环境安装依赖，记录版本
- 中文输出乱码：设置 `PYTHONIOENCODING=utf-8` 或显式编码
- 脚本长时间无响应：加 socket 超时与总时限，避免无限等待
