---
name: ldapdomaindump
description: 使用 ldapdomaindump 批量导出域内 LDAP 信息（用户、组、策略、信任），生成 HTML/JSON/Grep 结果便于检索。
license: AGPL-3.0-only
---

# 域内 LDAP 信息批量导出

适用版本：以 `pip:ldapdomaindump` 安装的 0.9.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。准备域账号与 DC 地址（可用 LDAP/LDAPS）。先确认是否允许明文 LDAP（389）或必须 LDAPS（636）；输出目录一次任务一个。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-u 'DOMAIN\user' -p pass` | 凭据（也支持 `-at` 哈希认证） |
| `-o OUTDIR` | 输出目录 |
| `--authtype NTLM/SIMPLE` | 认证方式 |
| `-r 192.0.2.10` | 目标 DC（也可直接跟 hostname） |
| `--no-html / --no-json / --no-grep` | 关闭不需要的格式 |

```bash
ldapdomaindump -u 'corp\alice' -p 'Passw0rd!' -o /work/run-001/ldap 192.0.2.10
```

## 解释结果

`domain_users.json` 含 `attributes.sAMAccountName`、`userAccountControl`（可判断禁用/不过期）、`servicePrincipalName`（可 Kerberoast）；`domain_computers.json` 含操作系统与委派标记；`domain_policy.json` 含锁定阈值。

## 故障与停止

- `invalidCredentials`：核对域前缀、账号状态与密码编码
- LDAP 签名要求导致失败：改用 LDAPS 或说明目标强制签名
- 导出为空：确认 Base DN 与读取权限（普通域用户默认可读大部分对象）
