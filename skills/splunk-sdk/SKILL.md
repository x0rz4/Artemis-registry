---
name: splunk-sdk
description: 使用 Splunk SDK 通过 REST API 执行检索与枚举（索引、告警、用户），用于日志侧取证与规则核对；检索范围受账号权限限制。
license: AGPL-3.0-only
---

# Splunk 检索与枚举

适用版本：以 `pip:splunk-sdk` 安装的 2.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。准备 Splunk 地址、端口与凭据（或 token）。先跑一条最小检索确认连通与权限，再扩大时间窗；`oneshot` 适合小结果，`export` 适合大结果流式处理。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `splunklib.client.connect(host, port, username, password)` | 建立连接 |
| `service.indexes / service.saved_searches` | 枚举索引与告警 |
| `service.jobs.oneshot('search ...', output_mode='json')` | 一次性检索 |
| `earliest_time / latest_time` | 限定时间窗，避免全量扫 |
| `service.jobs.export(...)` | 流式导出大结果 |

```bash
python3 -c "import splunklib.client as c; s=c.connect(host='splunk.example.com',port=8089,username='u',password='p'); print([i.name for i in s.indexes])"
```

## 解释结果

检索结果按 `results[]` 解析，关注 `_time`、`host`、`sourcetype` 与关键字段。先看字段分布（`| stats count by ...`）再取明细，避免把原始日志全量导出。

## 故障与停止

- `Authentication failed`：核对账号/令牌与 8089 管理端口可达性
- 检索超时：缩小时间窗或用 `export` 流式读取
- 结果为空：确认索引名、时间范围与时区
