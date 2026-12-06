---
name: curl
description: 使用 curl 精确构造 HTTP 请求并核对响应（状态码、头、body），是复现漏洞与保存证据的基础工具；不用于隐藏来源的批量抓取。
license: AGPL-3.0-only
---

# HTTP 请求复现与证据保存

适用版本：以 `apt:curl` 包为准（8.x）；`curl --version` 确认支持的协议与 TLS 后端。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。明确方法、URL、头、Cookie 与 body。复现时保存原始请求与响应（`-D` 存头、`-o` 存体）；避免把凭据写进 shell 历史或仓库文件。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-i / -I` | 输出头+体 / 只要头（HEAD） |
| `-sS -o body -D head` | 静默但报错、分离保存响应 |
| `-X / -d / --data-binary` | 方法 / 表单体 / 原始体（JSON 用这个） |
| `-H / -b / -c` | 自定义头 / 发送 Cookie / 保存 Cookie |
| `--max-time / --retry` | 超时与重试，避免卡死 |
| `-k --resolve` | 忽略证书校验 / 指定域名到 IP（复现 vhost 问题） |
| `-w '%{http_code} %{size_download}\n'` | 结构化输出关键指标 |

```bash
curl -sS -o /work/run-001/body.html -D /work/run-001/head.txt -w '%{http_code} %{size_download}\n' --max-time 15 -H 'Accept: application/json' 'https://app.example.com/api/item?id=1'
```

## 解释结果

先看状态码与 `Content-Type`，再看 `Location`/`Set-Cookie`/安全响应头。对比两次请求（正常 vs 篡改）的差异才是证据；把关键差异写进结论，不整段贴 body。

## 故障与停止

- 证书错误：先核对域名与 SNI，`-k` 只用于已确认的测试环境
- 连接超时：确认出口、代理与目标可达性，区分 DNS/TCP/TLS 阶段（`-v`）
- 响应被压缩/乱码：加 `--compressed` 或按实际编码解码
