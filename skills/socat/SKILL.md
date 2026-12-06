---
name: socat
description: 使用 socat 建立任意两端的字节流中继（端口转发、反弹 shell 稳定化、Unix socket 转 TCP），用于已授权环境的中继与调试。
license: AGPL-3.0-only
---

# 任意两端字节流中继

适用版本：以 `apt:socat` 包为准（1.7.x / 1.8.x）。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先写清两端地址：`TCP-LISTEN`、`TCP:`、`EXEC:`、`UNIX-CONNECT:` 只能成对使用。中继会长期驻留，需明确 `fork`、超时与日志位置，避免误暴露监听面。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `TCP-LISTEN:8080,reuseaddr,fork` | 监听并接受多个连接 |
| `TCP:127.0.0.1:80` | 连接到目标地址 |
| `EXEC:/bin/sh,pty,stderr` | 执行程序并把标准流接上（仅限授权环境） |
| `-v / -x` | 打印转发内容 / 十六进制，用于协议核对 |
| `-t / -T` | 单向超时，避免连接长期占用 |

```bash
socat -v TCP-LISTEN:8080,reuseaddr,fork TCP:127.0.0.1:80
```

## 解释结果

以“本地端口可连 + 实际请求返回预期内容”确认中继成功。`-v` 输出只用于定位协议差异，不整段落盘。

## 故障与停止

- `Address already in use`：换端口或先确认占用者，不盲目 kill
- 连上即断开：检查两端协议是否匹配（如 TLS 对明文）与是否需要 `fork`
- 日志暴涨：去掉 `-v` 或加超时，保留必要片段
