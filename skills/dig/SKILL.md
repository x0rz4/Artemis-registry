---
name: dig
description: 使用 dig 查询 DNS 记录、验证解析与委派关系，检查 AXFR 是否被错误开放；不用于大字典 DNS 爆破（用 dnsx）。
license: AGPL-3.0-only
---

# DNS 记录与委派核对

适用版本：以 `apt:dnsutils` 包为准（BIND 9.18+）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认要查的记录类型（A/AAAA/CNAME/MX/TXT/NS/SOA）与使用的解析器。对比多个权威/公共解析器的结果可以定位解析分裂；AXFR 只能在明确授权时尝试。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `+short` | 只输出答案值，便于脚本处理 |
| `@resolver` | 指定解析服务器，如 `@1.1.1.1` |
| `+noall +answer` | 只显示 answer 段 |
| `-x 192.0.2.10` | 反向解析 |
| `AXFR @ns.example.com example.com` | 区域传送，仅在授权范围内验证 |
| `+trace` | 从根开始跟踪委派链 |

```bash
dig +noall +answer @1.1.1.1 example.com A; dig +short example.com MX; dig +short -x 192.0.2.10
```

## 解释结果

看 `status`（NOERROR/NXDOMAIN/SERVFAIL）、`ANSWER SECTION` 与 `TTL`。`NXDOMAIN` 与 `SERVFAIL` 含义不同，不能都记成“不存在”。CNAME 链要展开后再判断最终地址。

## 故障与停止

- `SERVFAIL`：换解析器复核，可能是上游或权威配置问题，不当作记录不存在
- AXFR 被拒：记录为“已正确限制”，不是缺陷
- 结果与本地不一致：确认是否走了内网 DNS 或 hosts 覆盖
