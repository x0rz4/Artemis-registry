---
name: feroxbuster
description: 使用 feroxbuster 做递归目录发现，利用自动过滤与多线程收敛候选路径；递归会放大请求量，需设置深度与速率上限。
license: AGPL-3.0-only
---

# 递归目录发现

适用版本：以 `github:epi052/feroxbuster` 构建为准（2.x）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认起始 URL、字典、递归深度与速率。`--auto-tune` 会在遇到 429 时自动降速，建议开启；`--scan-limit` 控制并发扫描的目录数。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-u URL -w wordlist` | 目标与字典 |
| `-d / --depth` | 递归深度（0 表示不递归） |
| `-t / --rate-limit` | 并发与每秒请求上限 |
| `--auto-tune / --scan-limit` | 自动降速 / 并发目录数 |
| `-C / -S` | 过滤状态码 / 按大小过滤 |
| `--json -o out.json` | JSONL 输出 |

```bash
feroxbuster -u https://app.example.com -w /work/wordlists/common.txt -d 2 -t 20 --rate-limit 50 --auto-tune --json -o /work/run-001/ferox.jsonl
```

## 解释结果

JSONL 每行含 `url`、`status`、`content_length`、`wildcard`。`wildcard=true` 的行是通配响应，不能作为发现；递归发现的目录要标注层级，避免报告里混淆。

## 故障与停止

- 结果全是 wildcard：用 `--dont-filter` 观察基线，或换判定条件
- 请求量过大：降低 `-d`、`-t`，启用 `--scan-limit`
- 429 频繁：开 `--auto-tune`，仍频繁则停止并记录已覆盖范围
