---
name: interactsh-client
description: 使用 interactsh-client 生成回连域名并接收 DNS/HTTP 交互，验证盲注与 OOB 类漏洞；交互记录只用于证明触发，不用于外带真实数据。
license: AGPL-3.0-only
---

# OOB 回连验证

适用版本：以 `github:projectdiscovery/interactsh` 构建为准；`interactsh-client -h` 复核参数。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认可以使用公共 interactsh 服务，或使用自建 server/token。会话域名有有效期，测试要在有效期内完成；记录每次注入用的唯一子域，便于对应。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-v` | 实时打印交互（含来源 IP 与协议） |
| `-o oob.log` | 写日志，便于事后核对 |
| `-server / -token` | 自建服务与认证 |
| `-n 5 -poll-interval 10` | 拉取次数与间隔 |
| `-json` | 结构化输出 |

```bash
interactsh-client -v -o /work/run-001/oob.log -n 10 -poll-interval 10
```

## 解释结果

关注 `unique-id` 对应的 `protocol`（dns/http/smtp）、`remote-address` 与时间。命中说明目标发起了外连，需结合注入点与响应时间给出证据链。

## 故障与停止

- 没有任何交互：确认域名解析与目标出网能力，区分“未触发”与“出口被拦”
- 公共域被滥用拦截：改用自建 server 或换域名，记录限制
- 会话过期：重新申请域名，重新发起一次验证
