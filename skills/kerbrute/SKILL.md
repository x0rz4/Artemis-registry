---
name: kerbrute
description: 使用 kerbrute 做 Kerberos 用户名枚举与受控口令喷洒，控制锁定风险；先枚举再喷洒，绝不并发拉满。
license: AGPL-3.0-only
---

# Kerberos 用户枚举与受控喷洒

适用版本：以 `github:ropnop/kerbrute` 构建为准（1.0.3）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认域控地址与域名（`-d`）。枚举阶段（`userenum`）通常不触发锁定；喷洒阶段（`passwordspray`/`bruteuser`）会累计失败次数，必须先确认域锁定策略（通常 5 次/30 分钟）。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `userenum users.txt -d DOMAIN --dc DC_IP` | 用户名枚举（看 `VALID USERNAME`） |
| `passwordspray users.txt 'Spring2026!' -d DOMAIN --dc DC_IP` | 单口令喷洒 |
| `bruteuser -d DOMAIN --dc DC_IP` | 单账号多口令（高风险，慎用） |
| `--delay / --safe` | 请求间隔 / 安全模式（每账号 1 次尝试） |
| `-o out.txt` | 输出文件 |

```bash
kerbrute userenum /work/users.txt -d corp.example -dc 192.0.2.10 --delay 100ms -o /work/run-001/kerb-users.txt
```

## 解释结果

枚举输出区分 `VALID USERNAME` 与 `invalid username`；喷洒输出 `VALID LOGIN`。`KDC_ERR_PREAUTH_FAILED` 表示账号存在但口令错误（会计入失败次数），`KDC_ERR_C_PRINCIPAL_UNKNOWN` 表示账号不存在。

## 故障与停止

- `connection refused`/超时：确认 88 端口与 DC 地址，域名大小写与 Kerberos realm 一致
- 大量 `Pre-authentication required`：改用其他枚举方式，记录限制
- 触发锁定告警：立即停止，记录已尝试账号数，等待锁定窗口
