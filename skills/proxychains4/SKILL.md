---
name: proxychains4
description: 使用 proxychains4 让不支持代理的 TCP 工具经 SOCKS/HTTP 代理出口，配合 ssh -D、chisel 等隧道做内网访问；不改变目标范围。
license: AGPL-3.0-only
---

# 经代理链出口访问内网

适用版本：以 `apt:proxychains4` 包为准；配置文件默认 `/etc/proxychains4.conf`。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先确认代理可用（`curl --socks5` 试一次），再写配置。`strict_chain` 表示严格按序、任一代理失败即整体失败；`dynamic_chain` 允许跳过失效节点。DNS 解析方式（`proxy_dns`）会影响内网域名。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-f conf` | 使用指定配置文件，避免改动全局配置 |
| `[ProxyList] 段` | `socks5 127.0.0.1 1080` 一行一个 |
| `strict_chain / dynamic_chain` | 严格链 / 动态链 |
| `proxy_dns` | 让 DNS 也走代理，内网域名解析通常需要 |
| `-q` | 安静模式，减少输出噪声 |

```bash
proxychains4 -f /work/run-001/proxychains.conf -q curl -sS -o /dev/null -w '%{http_code}\n' http://10.0.0.5:8080/
```

## 解释结果

先用一次 `curl` 验证出口是否真的经过代理（对比目标侧看到的源地址），再运行实际工具。ICMP 与 UDP 通常不走代理，扫描结论要注明这一点。

## 故障与停止

- `connection refused` 到代理端口：先修隧道（ssh -D / chisel），不换目标
- 工具完全无输出：确认该工具是否使用 UDP/原始套接字（proxychains 不支持）
- DNS 解析失败：开启 `proxy_dns` 或直接使用 IP
