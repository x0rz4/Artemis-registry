---
name: waybackurls
description: 使用 waybackurls 从 Wayback Machine 提取域名下的历史 URL，作为接口与参数发现的补充输入；结果不代表当前可用。
license: AGPL-3.0-only
---

# Wayback 历史 URL 提取

适用版本：以 `github:tomnomnom/waybackurls` 构建为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。输入为域名（一行一个，可管道传入）。该工具只查 Wayback，覆盖不如 gau 全；需要更全的历史面时与 gau 结果合并去重。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-dates` | 同时输出快照时间戳 |
| `-no-subs` | 不包含子域 |
| `< domains.txt` | 从标准输入读域名 |

```bash
cat /work/domains.txt | waybackurls -no-subs | sort -u > /work/run-001/wayback.txt
```

## 解释结果

一行一个 URL。按扩展名与参数存在性过滤；把候选接口交给 httpx 验证存活，再决定是否进入参数测试。

## 故障与停止

- 无输出：确认域名拼写与 Wayback 收录情况，换 gau 复核
- 输出过大：先按 host/路径前缀收敛，保留原始文件
- 请求被限流：加延时或分域名跑，避免连续重试
