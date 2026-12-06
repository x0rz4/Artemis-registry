---
name: netmiko
description: 使用 Netmiko 通过 SSH/Telnet 与网络设备交互，执行只读命令并解析输出，用于设备配置核查与批量巡检。
license: AGPL-3.0-only
---

# 网络设备 CLI 交互

适用版本：以 `pip:netmiko` 安装的 4.x 为准；`device_type` 需与设备匹配。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认设备类型（`cisco_ios`/`huawei`/`juniper_junos` 等）、管理地址与凭据。批量执行时控制并发与 `global_delay_factor`，避免设备 CPU 过载或触发登录限制。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `ConnectHandler(**device)` | 建立连接 |
| `send_command('show run | include snmp')` | 单条命令并取输出 |
| `send_config_set([...])` | 配置模式（写操作，需授权） |
| `device_type` | 驱动类型，决定提示符与分页处理 |
| `global_delay_factor / fast_cli` | 延时与快速模式 |
| `use_textfsm=True` | 结构化解析（需 textfsm 模板） |

```bash
python3 -c "from netmiko import ConnectHandler; c=ConnectHandler(device_type='cisco_ios',host='192.0.2.1',username='u',password='p'); print(c.send_command('show version | include uptime')); c.disconnect()"
```

## 解释结果

命令输出是原始文本，先用 `| include`/`| section` 收窄再解析；结构化解析依赖模板是否覆盖该 OS 版本，失败时回退文本匹配。

## 故障与停止

- `NetmikoTimeoutException`：确认管理网、SSH 端口与 ACL
- `NetmikoAuthenticationException`：核对凭据与是否限制并发登录
- 分页卡住：设置 `terminal_length 0` 或调 `global_delay_factor`
