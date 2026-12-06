---
name: ligolo-ng
description: 使用 Ligolo-ng 建立 TUN 级反向代理，把内网网段路由到操作端，支持多网段直达与双向 bind；需要本机创建 TUN 接口的权限。
license: AGPL-3.0-only
---

# TUN 级反向代理与内网路由

适用版本：以 `github:nicocha30/ligolo-ng` 构建为准（0.7.x）；proxy 与 agent 版本需匹配。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。操作端需 root/管理员创建 TUN；确认 agent 落地方式与回连地址。proxy 启动后要 `interface_create` 并 `route_add` 才能访问内网网段。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `proxy -selfcert -laddr 0.0.0.0:11601` | 启动 proxy（自签证书） |
| `agent -connect PROXY:11601 -ignore-cert` | 目标侧 agent 回连 |
| `session / iface` | 选择会话、进入接口管理 |
| `interface_create --name ligolo` | 创建 TUN 接口 |
| `route_add --name ligolo --route 10.0.0.0/24` | 把内网网段路由进隧道 |
| `start` | 启动转发 |

```bash
sudo ./proxy -selfcert -laddr 0.0.0.0:11601
```

## 解释结果

`session` 中显示 agent 信息（主机名、网段、监听端口）；`iface` 的 `route_add` 成功后才可用 `curl`/`nmap` 直接访问内网地址。转发后本机路由表会变化，任务结束要清理。

## 故障与停止

- 无法创建 TUN：缺少 root/管理员或 TUN 模块，报告环境限制
- agent 连不上：核对回连地址、出网策略与 `-ignore-cert`
- 路由加了但访问不通：确认 `start` 已执行、目标网段与 agent 所在网段一致
