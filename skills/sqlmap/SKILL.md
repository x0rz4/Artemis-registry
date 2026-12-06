---
name: sqlmap
description: 使用 sqlmap 对已确认的注入点做检测与利用验证（布尔/报错/时间盲注、堆叠查询），并在授权范围内验证可读数据；不用于对未授权站点批量扫描。
license: AGPL-3.0-only
---

# SQL 注入检测与利用验证

适用版本：以 `apt:sqlmap` 包为准（1.8.x）；`sqlmap --version` 复核，参数与 tamper 脚本随版本变化。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先手工确认参数可疑（`'`、`1 and 1=1`、`1 and 1=2` 响应差异），再用 sqlmap 复核。明确 level/risk 与请求速率；`--risk 3` 会尝试更新/删除类语句，只在明确授权时使用。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-u URL / -r req.txt` | 单 URL / 从请求文件读取（含 Cookie、Header） |
| `--batch --random-agent` | 非交互 + 随机 UA，适合平台调用 |
| `--level 1-5 --risk 1-3` | 检测深度与危险动作等级 |
| `--dbms --technique` | 指定后端与注入技术（BEUSTQ），减少无效请求 |
| `--delay --threads` | 请求间隔与并发，遵守任务限速 |
| `--dbs --tables --dump` | 逐级验证可读范围；只取必要字段 |
| `--tamper` | 编码绕过脚本，按 WAF 指纹选择 |

```bash
sqlmap -u 'http://app.example.com/item?id=1' --batch --level 2 --risk 1 --technique BE --threads 1 --delay 1 --dbs
```

## 解释结果

关注 `Parameter`、`Type`（boolean-based/time-based/error-based）、`Payload`、`back-end DBMS`。`--dump` 只取证明所需的最小列；输出目录 `~/.local/share/sqlmap/output/<host>/` 保留 log 与 payload 供复核。

## 故障与停止

- 全部 `not injectable`：降低 `--level` 依赖的猜测、改用 `-r` 带上完整请求头与 Cookie，或手工验证后再试
- 大量 429/403：停止，降低速率或改用 `--delay`，必要时先做 WAF 识别（wafw00f）
- `--os-shell` 失败：多为权限或文件写限制，记录错误原文，不反复尝试不同路径
- 时间盲注误报：用 `--time-sec` 提高阈值并重复验证一次
