---
name: masscan
description: 使用 masscan 对已授权网段做大规模端口快扫，用速率上限与排除文件控制影响，并把结果交给 nmap 做版本确认；不替代服务识别。
license: AGPL-3.0-only
---

# 大范围端口快扫与交接

适用版本：以 `apt:masscan` 包为准（1.3.x 系列）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。masscan 自行构造报文，通常需要 root 或 `CAP_NET_RAW`。必须先估算包速率对目标与出口链路的影响，并把已知无需探测的地址写入 `--excludefile`。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-p 1-65535 / -p 80,443` | 端口集合或区间；区间越大越慢 |
| `--rate` | 每秒发包数；先低后高，按链路与授权上限调整 |
| `--excludefile` | 排除文件，一行一个 CIDR |
| `--wait` | 发完后等待回包的秒数；太小会漏结果 |
| `-oJ / -oL` | JSON / 列表输出，JSON 便于解析 |

```bash
masscan 192.0.2.0/24 -p 1-10000 --rate 500 --wait 3 -oJ /work/run-001/masscan.json
```

## 解释结果

JSON 是数组，每项含 `ip`、`ports[].port`、`ports[].status`、`timestamp`。masscan 只报端口开放，不识别服务；把命中的 `ip:port` 交给 nmap `-sV` 或 kscan 复核。

## 故障与停止

- 权限不足或无法创建原始套接字：报告需要的能力/root，不擅自改内核参数
- 结果明显偏少：提高 `--wait` 或降低 `--rate` 后只补测同一批目标一次
- 目标侧限速或告警：立即降速或停止，记录已覆盖范围
