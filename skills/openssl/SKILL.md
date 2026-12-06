---
name: openssl
description: 使用 openssl 命令行做 TLS 握手检查、证书字段解析与本地加解密/摘要计算，用于证据核对；不用于绕过证书校验的业务访问。
license: AGPL-3.0-only
---

# TLS 握手与证书字段核对

适用版本：以 `apt:openssl` 包为准（3.x 系列）；不同发行版的套件名与默认策略不同。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认目标 `host:port` 与 SNI（虚拟主机必须显式 `-servername`）。只读取证书与握手结果，不改动目标配置。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `s_client -connect h:p -servername h` | 建立握手并打印证书链 |
| `-showcerts / -verify_return_error` | 打印完整链 / 让校验失败直接报错 |
| `x509 -noout -text / -dates -subject` | 解析证书字段与有效期 |
| `dgst -sha256 / enc -d -aes-256-cbc` | 本地摘要 / 解密，处理已获授权的样本 |
| `s_client -tls1_2 / -ciphersuites` | 验证特定协议或套件是否启用 |

```bash
openssl s_client -connect app.example.com:443 -servername app.example.com </dev/null 2>/dev/null | openssl x509 -noout -subject -dates -ext subjectAltName
```

## 解释结果

关注 `subject`、`issuer`、`notBefore/notAfter`、`subjectAltName` 与协商到的 `Protocol`/`Cipher`。自签或过期要给出具体字段，不用“证书有问题”概括。

## 故障与停止

- 握手被拒或无响应：核对端口、SNI 与目标协议版本，区分网络问题与配置问题
- `verify error`：记录错误码（如 self-signed、unable to get local issuer），保留链信息
- 套件全不匹配：确认目标是否只支持 TLS1.3 或特定套件，按实际协商结果记录
