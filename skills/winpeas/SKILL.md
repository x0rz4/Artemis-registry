---
name: winpeas
description: 使用 WinPEAS 在已获得会话的 Windows 主机上枚举提权面（服务权限、计划任务、注册表、凭据、补丁），输出按类别整理。
license: AGPL-3.0-only
---

# Windows 提权枚举

适用版本：以 `script` 方式部署的 winPEASx64.exe（PEASS-ng 快照）为准，默认路径 `/opt/winpeas/winPEASx64.exe`。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认目标架构（x64/x86）与落地方式；`-a` 会做更慢的深度检查。输出可能很大，建议 `| Out-File` 或重定向到文件后再取回。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `winPEASx64.exe` | 默认检查 |
| `-a` | 全量深度检查 |
| `systeminfo / userinfo / servicesinfo` | 按类别只跑一项 |
| `-q` | 不打印 banner |
| `> out.txt` | 重定向保存 |

```bash
C:\Windows\Temp\winPEASx64.exe systeminfo servicesinfo > C:\Windows\Temp\peas.txt 2>&1
```

## 解释结果

重点：`Services with unquoted path`、`Modifiable service binaries`、`AlwaysInstallElevated`、`Autologon credentials`、`SeImpersonatePrivilege`、缺失补丁。每条要给路径与权限证据。

## 故障与停止

- 被 AV/EDR 拦截：记录拦截行为，不反复变形尝试
- 执行权限不足：换用户可写目录并确认可执行策略
- 输出过大难读：按类别分次执行，只保留相关段落
