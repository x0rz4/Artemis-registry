---
name: chisel
description: 使用 chisel 通过 HTTP 隧道建立 TCP/UDP/SOCKS 转发，穿透受限网络访问内网服务；隧道两端都要在授权范围内。
license: AGPL-3.0-only
---

# HTTP 隧道与端口转发

适用版本：以 `github:jpillora/chisel` 构建为准（1.10.x）；两端版本应一致。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认服务端部署位置（可被访问的一侧）与客户端所在网络。`server` 端开启 `--reverse` 才允许反向隧道；认证用 `--auth user:pass`，不要裸露在公网。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `server -p 8080 --auth u:p --reverse` | 服务端监听并允许反向隧道 |
| `client SERVER:8080 R:socks` | 客户端建立反向 SOCKS |
| `R:1080:socks` | 反向 SOCKS 代理（本地监听 1080） |
| `8081:127.0.0.1:80` | 本地端口转发到远端服务 |
| `--fingerprint` | 校验服务端指纹，防止连错 |

```bash
./chisel client --auth u:p 192.0.2.10:8080 R:1080:socks
```

## 解释结果

客户端日志显示 `Connected` 与隧道列表即建立成功；用 `curl --socks5 127.0.0.1:1080` 验证出口。SOCKS 只走 TCP，UDP 需显式 `R:udp` 规则。

## 故障与停止

- `connection refused`：核对服务端端口、`--reverse` 与认证
- 隧道建立但访问失败：确认目标服务只监听 127.0.0.1 时要用 `R:port:127.0.0.1:port`
- 版本不匹配：两端统一版本后重试
