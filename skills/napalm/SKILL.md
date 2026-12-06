---
name: napalm
description: 使用 NAPALM 统一驱动多厂商网络设备，读取配置、接口与路由表，用于网络设备配置审计；写操作需单独授权。
license: AGPL-3.0-only
---

# 网络设备配置审计

适用版本：以 `pip:napalm` 安装的 4.x 为准；驱动支持取决于设备型号与 OS 版本。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认设备厂商与驱动（`ios/eos/junos/nxos_ssh`）、管理地址与凭据。先 `get_facts()` 验证连通与驱动匹配，再取配置；`optional_args` 里可设 `secret`、端口。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `get_network_driver('ios')` | 选择驱动 |
| `device.open() / close()` | 建立/关闭连接 |
| `get_facts()` | 主机名、型号、版本 |
| `get_config(retrieve='running')` | 取运行配置（敏感） |
| `get_interfaces() / get_arp_table()` | 接口与 ARP |
| `optional_args={'secret': ...}` | enable 密码等 |

```bash
python3 -c "from napalm import get_network_driver; d=get_network_driver('ios'); dev=d('192.0.2.1','admin','pass'); dev.open(); print(dev.get_facts()['hostname']); dev.close()"
```

## 解释结果

`get_facts()` 返回 `vendor/model/os_version/hostname/uptime`；配置文本只截取关键段（ACL、SNMP、AAA、路由协议）做审计，不整段落盘。

## 故障与停止

- 驱动不匹配：按设备实际 OS 换驱动，记录型号
- 认证失败：核对是否需 enable secret 或 SSH 版本
- 超时：确认管理网可达与 ACL 放行
