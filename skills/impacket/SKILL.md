---
name: impacket
description: 使用 Impacket 工具集（smbexec/wmiexec/secretsdump/getTGT 等）做 SMB/NTLM/Kerberos 协议级操作与凭据提取验证；每一步都会在目标留痕。
license: AGPL-3.0-only
---

# SMB/NTLM 协议级操作

适用版本：以 `script` 方式部署的 Impacket 0.12.x 为准；`impacket-smbexec -h` 等逐个子工具复核。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先确认凭据类型（明文/哈希/票据）与目标协议。`secretsdump` 会读取 SAM/LSA/NTDS，属高影响操作；`smbexec`/`wmiexec` 会在目标创建服务或进程。执行前确认授权范围与留痕可接受。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `smbexec DOMAIN/user:pass@target` | 服务方式执行命令（创建/删除服务） |
| `wmiexec DOMAIN/user@target -hashes :NTLM` | WMI 执行，较隐蔽但仍有日志 |
| `secretsdump -just-dc-user krbtgt DOMAIN/user:pass@DC` | 定向提取，减少数据量 |
| `getTGT.py DOMAIN/user:pass -dc-ip DC` | 获取 TGT 票据 |
| `smbclient.py DOMAIN/user:pass@target` | 交互式 SMB 浏览 |
| `-dc-ip / -target-ip` | 显式指定域控与目标 IP |

```bash
impacket-wmiexec corp.example/alice:'Passw0rd!'@192.0.2.10 -dc-ip 192.0.2.5 'whoami /priv'
```

## 解释结果

执行类工具返回命令输出与 `[*] Launching` 日志；`secretsdump` 输出 `domain\user:RID:LM:NT:::`, 只保留证明所需的少量条目。失败时区分认证失败、权限不足与协议被禁用。

## 故障与停止

- `STATUS_LOGON_FAILURE`：核对域前缀与哈希格式（`LM:NT`，空 LM 用 `:NT`）
- `rpc_s_access_denied`：权限不足，改只读子工具或记录限制
- 服务创建被拒：目标限制远程服务，改用 wmiexec 或记录为不可行
