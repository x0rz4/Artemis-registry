---
name: tcpdump
description: 使用 tcpdump 在指定网卡按 BPF 表达式抓包并存成 pcap，用于流量取证与协议核对；不用于绕过加密或长期全量留存。
license: AGPL-3.0-only
---

# 按 BPF 抓包与流量取证

适用版本：以 `apt:tcpdump` 包为准（4.99.x 系列）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认网卡名（`tcpdump -D`）、抓包权限与磁盘空间。过滤器尽量前置到 BPF，避免先全量抓再过滤；抓包时长与文件大小上限要事先约定。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-i <iface> / -i any` | 指定网卡 / 全部接口 |
| `-nn` | 不做名称解析，避免额外 DNS 噪声 |
| `-s 0` | 抓完整包；默认截断会丢失载荷 |
| `-w cap.pcap / -r cap.pcap` | 写文件 / 读文件 |
| `-A / -X` | 按 ASCII / 十六进制查看载荷，仅用于已授权的明文协议 |
| `'host 192.0.2.10 and port 80'` | BPF 表达式，按五元组收窄 |

```bash
tcpdump -i eth0 -nn -s 0 -w /work/run-001/cap.pcap 'host 192.0.2.10 and tcp port 80'
```

## 解释结果

pcap 用 `tcpdump -r` 复核时序与重传，或用 tshark 做字段级统计。汇报只给五元组、包数、时间窗与关键载荷片段；不要粘贴整段会话或凭据。

## 故障与停止

- `Permission denied`：需要 root 或 `CAP_NET_RAW`，报告能力缺口
- 抓不到包：核对网卡、目标是否走该接口、BPF 是否过窄
- 文件增长过快：加 `-C` 轮转或缩短时长，保留已抓部分
