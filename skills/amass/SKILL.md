---
name: amass
description: 使用 OWASP Amass 做主动/被动子域枚举与资产关联，输出可交给 dnsx/httpx 的主机清单；默认被动模式以减少对目标的直接请求。
license: AGPL-3.0-only
---

# 子域枚举与资产关联

适用版本：以 `github:OWASP/Amass` 构建为准（v4 系列）；`amass enum -h` 复核子命令。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先配置 `~/.config/amass/config.yaml` 里的数据源 API Key（缺 Key 的数据源会静默跳过）。主动模式（`-active`）会直接解析与探测，需确认允许；被动模式依赖第三方数据源。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `enum -d domain` | 子命令与根域名 |
| `-passive` | 只查第三方数据源，不直接接触目标 |
| `-active` | 主动解析/探测，噪声更大 |
| `-o out.txt / -json out.json` | 输出文件 / JSON |
| `-timeout` | 整体分钟数上限 |
| `intel -whois -d domain` | 反查组织关联的域名（范围线索） |

```bash
amass enum -passive -d example.com -timeout 10 -o /work/run-001/amass.txt
```

## 解释结果

文本输出一行一个主机名；JSON 里含 `name`、`domain`、`addresses`、`sources`。数据源命中的历史记录可能已失效，全部经 dnsx 复核后再用。

## 故障与停止

- 结果很少：检查数据源 Key 与网络出口，说明“未配置数据源”而不是“无子域”
- 运行时间过长：设 `-timeout`，保留已写出的部分结果
- 被数据源限流：停止并记录，不反复重跑同一批
