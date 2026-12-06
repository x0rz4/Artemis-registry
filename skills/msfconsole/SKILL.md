---
name: msfconsole
description: 使用 Metasploit Framework 做漏洞验证、payload 生成与会话管理（msfconsole/msfvenom），按模块选项核对影响；所有动作限定授权目标。
license: AGPL-3.0-only
---

# 漏洞验证与会话管理

适用版本：以 `script` 方式部署的 Metasploit 6.x 为准；`msfconsole -v`、`msfvenom -h` 复核模块与参数。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。先 `search` 模块并 `info` 读 `Options`/`Description`/`References`，确认目标版本匹配。`RHOSTS`、`RPORT`、`TARGETURI`、`LHOST` 必须逐项核对；`check` 支持时先 check 再 exploit。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `search cve:XXXX-XXXX type:exploit` | 按 CVE 或关键字检索 |
| `use <module> / info / show options` | 选择模块并核对必填项 |
| `check / exploit -j` | 先检查 / 后台执行 |
| `setg RHOSTS / LHOST / LPORT` | 全局选项，减少重复设置 |
| `msfvenom -p <payload> LHOST= LPORT= -f exe -o out.exe` | 生成 payload（落地需授权） |
| `sessions -l / -i <id>` | 会话管理 |
| `db_import / hosts / services` | 导入 nmap 结果并查看资产 |

```bash
msfconsole -q -x 'use auxiliary/scanner/smb/smb_version; set RHOSTS 192.0.2.0/24; set THREADS 4; run; exit'
```

## 解释结果

关注模块输出的 `[+]` 命中行与 `check` 返回码（`vulnerable`/`safe`/`unknown`）。会话建立后先确认权限（`getuid`/`sysinfo`），不要在未确认范围时横向扩散。

## 故障与停止

- `check` 返回 unknown：模块不支持检测，需人工比对版本证据
- exploit 无会话：核对 payload 与目标架构、LHOST 可达性、目标防护，记录错误
- 数据库未初始化：`msfdb init` 后再用 `db_import`，不影响模块本身执行
