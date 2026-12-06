---
name: hashcat
description: 使用 hashcat 对已获取的哈希做离线口令恢复，按哈希类型选模式、按算力选攻击方式，并解释 potfile 与状态输出。
license: AGPL-3.0-only
---

# 离线口令恢复

适用版本：以 `apt:hashcat` 包为准（6.2.x）；`hashcat -I` 查看可用后端，`hashcat --example-hashes` 核对模式号。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先确定哈希类型（`-m`），用 `hashid`/`--identify` 辅助但必须人工确认（同长度多类型易混）。确认算力来源（CPU/GPU）与字典规模，估算时间窗；离线破解不受目标限速，但受本机资源约束。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-m 1000 / -m 5600` | NTLM / NetNTLMv2 等模式号 |
| `-a 0 -w 3` | 字典攻击 / 工作负载档位 |
| `-a 3 ?l?l?l?l?d?d` | 掩码攻击，按已知口令策略定制 |
| `-r rules/best64.rule` | 规则扩展，显著提升命中率 |
| `--potfile-path / -o` | potfile 与结果输出 |
| `--status --status-timer 30` | 进度与 ETA |
| `--username --show` | 带用户名解析 / 只显示已破解 |

```bash
hashcat -m 1000 -a 0 /work/run-001/ntlm.txt /work/wordlists/rockyou.txt -r /usr/share/hashcat/rules/best64.rule -w 3 --status --status-timer 30 -o /work/run-001/cracked.txt
```

## 解释结果

`Status...: Cracked/Exhausted` 与 `Recovered` 比例是核心结论；`--show` 输出 `hash:plain`。先跑小字典验证模式正确（能解出已知样例），再上大字典。

## 故障与停止

- `No hash-mode matches`：模式号与哈希格式不符，用 `--example-hashes` 对齐
- `Exhausted` 且无结果：扩大字典或换攻击方式，记录已尝试范围
- GPU/OpenCL 报错：回退 `-D 1`（CPU）验证流程，报告算力限制
