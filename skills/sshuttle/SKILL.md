---
name: sshuttle
description: 使用 sshuttle 通过 SSH 把远端网段路由到本机（无需远端 root，需本机 root/管理员），实现路由级内网访问；仅限授权网段。
license: AGPL-3.0-only
---

# SSH 路由级内网访问

适用版本：以 `apt:sshuttle` 包为准（1.1.x）；`sshuttle --version` 复核。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认跳板机 SSH 可达、本机可提权（创建路由与 iptables/nft 规则）。`-r user@jump` 指定跳板，后面跟要路由的网段；DNS 可用 `--dns` 转发。退出时会清理规则，异常退出需手动核对。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-r user@jump` | 跳板机（SSH 目标） |
| `10.0.0.0/24` | 需要路由的远端网段（可多个） |
| `--dns` | 转发 DNS 查询（内网域名需要） |
| `-x 10.0.0.5` | 排除单个地址 |
| `-e 'ssh -p 2222'` | 自定义 SSH 命令与端口 |
| `--method nft / tproxy` | 转发实现方式，按内核与权限选择 |

```bash
sudo sshuttle -r ops@192.0.2.10 10.10.0.0/24 --dns -e 'ssh -o ConnectTimeout=10'
```

## 解释结果

启动后输出 `Connected to server` 与路由规则；用 `ip route` 确认网段已指向本地 tun/转发，再访问内网地址验证。退出后确认规则已清理（`iptables -t nat -L`）。

## 故障与停止

- `Failed to setup redirector`：缺少 root 或与现有防火墙规则冲突，报告环境限制
- `Connection refused` 到跳板：核对 SSH 端口与凭据
- 能连但访问不通：确认目标网段与跳板可达性、是否需要 `--dns`
