---
name: gau
description: 使用 gau 从 Wayback/Common Crawl/OTX 拉取历史 URL，补充爬虫覆盖不到的接口与参数；历史 URL 可能已下线，需逐条复核。
license: AGPL-3.0-only
---

# 被动历史 URL 收集

适用版本：以 `github:lc/gau` 构建为准；`gau --help` 复核 provider 名称。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。明确根域名与是否包含子域。第三方数据源只返回历史快照，不能证明当前可访问；输出量可能很大，先做去重与路径过滤再交给 httpx。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `--subs` | 包含子域 |
| `--providers wayback,commoncrawl,otx` | 选择数据源 |
| `--blacklist / --fc / --mc` | 按扩展名或状态码过滤 |
| `--threads / --timeout` | 并发与超时 |
| `--o out.txt` | 输出文件（`--o` 为长选项写法） |

```bash
gau example.com --subs --providers wayback,commoncrawl --threads 5 --o /work/run-001/gau.txt
```

## 解释结果

一行一个 URL。先按 host 与路径前缀统计，挑出含参数的接口；`?` 后参数名是后续测试入口，但需确认接口仍存在（交给 httpx/katana 复核）。

## 故障与停止

- 输出为空：换 provider 或确认域名是否被收录，说明数据源限制
- 大量重复/噪声：用 `sort -u` 与路径过滤收敛，不直接全量扫描
- 数据源超时：减少 provider，保留已获取部分
