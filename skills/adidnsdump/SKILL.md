---
name: adidnsdump
description: 使用 adidnsdump 枚举 ADIDNS 区域记录，发现内网主机名与非常规记录（含默认隐藏的 A 记录），补充 DNS 资产面。
license: AGPL-3.0-only
---

# ADIDNS 记录枚举

适用版本：以 `pip:adidnsdump` 安装的 1.9.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。准备域账号与 DC。默认只列出有读权限的记录，`-r` 会尝试通过 LDAP 读取 `dnsNode` 的隐藏值；需要相应权限。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-u 'DOMAIN\user' -p pass` | 凭据 |
| `-r` | 解析并打印记录数据（含隐藏记录） |
| `--dns-tcp` | 使用 DNS over TCP |
| `-o records.csv` | 输出 CSV |
| `--print-zones` | 只列区域 |

```bash
adidnsdump -u 'corp\alice' -p 'Passw0rd!' -r 192.0.2.10 -o /work/run-001/adidns.csv
```

## 解释结果

CSV 含 `name`、`type`、`value`。把解析出的主机名与 IP 并入资产清单，注意区分静态记录与动态注册（工作站会变化）。

## 故障与停止

- 只看到区域看不到记录：加 `-r` 并确认账号对 `dnsNode` 有读权限
- `LDAP` 拒绝：核对认证方式与 DC 地址
- 输出含大量过期工作站：以时间与类型过滤，报告注明时效性
