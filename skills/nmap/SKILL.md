---
name: nmap
description: 使用 nmap 对已确认范围的主机做端口发现、服务与版本识别，并按需选择 NSE 脚本，最后解释 -oA 输出；不用于未授权的大范围快速扫描。
license: AGPL-3.0-only
---

# 端口发现与服务版本识别

适用版本：以 `apt:nmap` 发行版包为准（Debian/Ubuntu 7.x 系列），升级后按 `nmap --version` 复核参数与脚本目录。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先确定目标表达式（单个 IP、CIDR 或 `-iL` 文件）、端口策略与时间预算。默认 1000 端口不足以覆盖高位服务，`-p-` 全端口需要更长时限；首次探测不要同时叠加版本识别与大量脚本。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-sV -sC` | 版本识别 / 默认脚本集；脚本会发额外请求，先确认允许 |
| `-p- / -p 80,443,8000-8100` | 端口范围；范围越大时限越长 |
| `-T3 / --max-rate` | 时序模板 / 每秒包上限；任务限速优先于模板 |
| `-Pn` | 跳过主机发现；已知存活但被 ICMP 过滤时使用 |
| `--script <名> --script-args` | 定向 NSE 脚本；不要无选择地跑 `--script all` |
| `-oA /work/run-001/nmap` | 同时输出 .nmap/.xml/.gnmap，后续解析用 XML |

```bash
nmap -sV -Pn -p 22,80,443,8080 --max-rate 200 -oA /work/run-001/nmap 192.0.2.10
```

## 解释结果

以 XML（`-oX`）为解析入口：`host` → `ports/port` 的 `portid`、`state`、`service name/product/version`；`state=filtered` 表示无回包，不等于端口关闭。脚本结果在 `script` 节点，需按脚本语义复核，不能直接当漏洞结论。

## 故障与停止

- 大量 filtered：记录丢包比例，降低速率或改 `-Pn` 复测一小批，不扩大网段
- 脚本报错或超时：单独对已确认开放端口重跑该脚本一次，保留错误输出
- `-oA` 文件为空：检查退出状态与目标表达式，区分“无响应”与“参数错误”
