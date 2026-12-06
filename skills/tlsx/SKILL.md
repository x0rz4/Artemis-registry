---
name: tlsx
description: 使用 tlsx 批量提取目标 TLS 证书的 CN/SAN、有效期与颁发者，用于资产扩展与证书过期排查；证书里的域名仍需范围确认后才能继续探测。
license: AGPL-3.0-only
---

# 批量证书信息提取

适用版本：以 `github:projectdiscovery/tlsx` 构建为准；字段随版本变化，升级后按 `tlsx -h` 复核。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。输入为已确认范围的 `host:port` 列表。批量提取会与目标大量握手，先确认速率；证书 SAN 里出现的域名属于线索，不等于授权范围。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-l hosts.txt / -u host` | 文件 / 单个目标 |
| `-san -cn -so` | 输出 SAN / CN / 颁发者 |
| `-expired -self-signed -mismatched` | 只看过期 / 自签 / 域名不匹配 |
| `-json -o out.json` | JSONL 输出，便于后续提取 |
| `-rl / -c` | 每秒请求上限 / 并发 |

```bash
tlsx -l /work/hosts.txt -san -cn -expired -json -o /work/run-001/tlsx.jsonl -rl 20 -c 10
```

## 解释结果

逐行 JSON，重点 `host`、`port`、`subject_cn`、`subject_an`、`not_after`、`issuer_cn`、`expired`。把新出现的域名写入待确认清单，不自动纳入扫描目标。

## 故障与停止

- 大量 `failed` 行：多为端口非 TLS 或超时，记录失败比例，不逐条重试
- 证书字段为空：确认是否命中了非 TLS 端口或需要 SNI
- 握手被重置：降低并发，仅补测失败子集一次
