---
name: dnsx
description: 使用 dnsx 批量解析、提取记录并做受控 DNS 爆破，把子域候选收敛成可解析主机；爆破规模必须与任务预算一致。
license: AGPL-3.0-only
---

# 批量解析与受控 DNS 爆破

适用版本：以 `github:projectdiscovery/dnsx` 构建为准；字段随版本变化，升级后按 `dnsx -h` 复核。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。输入为子域候选列表（来自 subfinder/amass）。爆破需要明确的字典与速率；`-wd` 会向权威解析器发大量查询，先确认允许。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-l subs.txt` | 输入文件 |
| `-a -resp -cname` | 输出 A 记录 / 带响应 / CNAME |
| `-wd wordlist -d domain` | DNS 爆破；与 `-l` 分开使用 |
| `-json -o out.jsonl` | JSONL 输出 |
| `-rl / -t` | 每秒查询上限 / 并发 |
| `-rcode noerror` | 按返回码过滤，先看整体分布再收敛 |

```bash
dnsx -l /work/subs.txt -a -resp -json -o /work/run-001/dnsx.jsonl -rl 50 -t 20
```

## 解释结果

逐行 JSON，重点 `host`、`a`、`cname`、`status_code`、`resolver`。通配解析会让爆破结果全命中，先用随机子域测一次。可解析主机再交给 httpx。

## 故障与停止

- 全部 NXDOMAIN：核对字典与域名拼写，确认解析器可用
- 疑似通配解析：用随机标签验证，必要时改用其他判定条件
- 大量超时：降低 `-rl`，只补测失败子集一次
