---
name: testssl.sh
description: 使用 testssl.sh 检查目标 TLS 配置弱项（协议版本、套件、证书、已知漏洞），并按严重级别解释 JSON 结果；不用于压力测试。
license: AGPL-3.0-only
---

# TLS 配置弱项检查

适用版本：以 `apt:testssl.sh` 包为准；脚本内置 OpenSSL，升级后复核 `--help` 与输出字段。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认目标域名与端口、是否需要 SNI。默认全量检查项较多，先用 `--fast` 或 `-p` 限定范围，再对关键项复核。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-p / -S / -P` | 只跑协议 / 服务 / 协议+套件相关检查 |
| `--severity HIGH` | 只输出不低于该级别的发现 |
| `--jsonfile out.json / --json-pretty` | 机器可读输出 |
| `--fast` | 跳过部分慢速检查（如部分漏洞探测） |
| `--sneaky / --assuming-http` | 降低握手噪声 / 对 HTTP 端口强制 TLS 探测 |

```bash
testssl.sh --fast --severity MEDIUM --jsonfile /work/run-001/tls.json https://app.example.com:443
```

## 解释结果

JSON 是对象数组，重点看 `id`、`severity`、`finding`，以及 `protocols`/`cipherlist` 相关条目。`OK`/`INFO` 不是缺陷；`HIGH`/`CRITICAL` 需给出证据行与复现命令。

## 故障与停止

- 握手失败：核对 SNI、端口与是否真的启用了 TLS，区分“服务不支持”与“扫描错误”
- 检查项被跳过：记录 `--fast` 的覆盖缺口，必要时对单项补跑
- 目标限流或连接重置：降低并发/加延时，重复错误即停止
