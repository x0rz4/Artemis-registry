---
name: netexec
description: 使用 NetExec（nxc）对 SMB/WinRM/LDAP/MSSQL 做凭据验证、共享与权限枚举、以及受控命令执行验证；所有动作限定在授权主机。
license: AGPL-3.0-only
---

# SMB/WinRM 凭据验证与枚举

适用版本：需源码安装（PyPI 已撤包）；以 `pipx install git+https://github.com/Pennyw0rth/NetExec` 部署后 `nxc --version` 确认。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。准备目标列表、协议与凭据（密码/哈希/Kerberos）。先用 `--shares`/`--users` 这类只读模块验证凭据有效，再考虑执行类模块；执行会在目标留痕。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `smb 192.0.2.0/24 -u user -p pass` | 协议 + 目标 + 凭据 |
| `-H <NTLM>` | 哈希认证（Pass-the-Hash） |
| `--shares / --users / --groups` | 只读枚举 |
| `--local-auth` | 本地账号认证 |
| `-x 'whoami' / -X ps` | 执行命令 / 执行 PowerShell（留痕） |
| `--continue-on-success` | 喷洒时不因首个成功而停止 |
| `-k --use-kcache` | Kerberos 认证 |

```bash
nxc smb 192.0.2.0/24 -u alice -p 'Passw0rd!' --shares --continue-on-success
```

## 解释结果

每行形如 `SMB 192.0.2.10 445 HOST [+] corp\alice:Passw0rd! (Pwn3d!)`；`(Pwn3d!)` 表示具备管理员权限。`[-]` 为认证失败，`[+]` 为成功。把主机、协议、权限级别整理成表。

## 故障与停止

- 全部 `STATUS_LOGON_FAILURE`：核对域前缀、账号状态与是否需 `--local-auth`
- `STATUS_ACCOUNT_LOCKED_OUT`：立即停止喷洒，记录已尝试主机数
- 执行模块失败：多为权限或 AV/EDR 拦截，记录错误原文，不反复换 payload
