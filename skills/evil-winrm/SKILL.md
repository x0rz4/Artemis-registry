---
name: evil-winrm
description: 使用 Evil-WinRM 通过 WinRM 建立已授权主机的交互式 shell，支持文件上传下载与 PowerShell 脚本加载；凭据必须来自授权范围。
license: AGPL-3.0-only
---

# WinRM 交互式会话

适用版本：以 `script` 方式安装的 evil-winrm 3.x 为准；`evil-winrm -h` 复核参数。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认目标 5985/5986 可达、账号具备 WinRM 访问权限（常见于管理员组）。明文或哈希认证均可；`-S` 走 HTTPS（5986）。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-i host -u user -p pass` | 目标与凭据 |
| `-H <NTLM>` | 哈希认证 |
| `-S -P 5986` | HTTPS 与端口 |
| `-e / -r` | 脚本目录 / 上传下载目录 |
| `-s script.ps1` | 加载本地 ps1（调用前需 `menu` 或直接函数名） |
| `-x 'command'` | 执行单条命令后退出 |

```bash
evil-winrm -i 192.0.2.10 -u alice -p 'Passw0rd!' -S -P 5986
```

## 解释结果

进入后先 `whoami /priv`、`hostname`、`ipconfig` 确认身份与位置。上传下载都留痕；汇报只写会话存在与权限级别，不贴完整交互记录。

## 故障与停止

- `WinRM` 连接被拒：确认服务开启与端口，区分网络与权限问题
- 认证失败：核对域前缀、哈希格式与账号是否在 Remote Management Users
- 脚本加载报错：检查执行策略与脚本路径，改用 `-x` 单条验证
