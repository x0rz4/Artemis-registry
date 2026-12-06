---
name: bloodhound-python
description: 使用 bloodhound-python 采集 AD 关系数据（ACL、委派、会话、组成员），生成可导入 BloodHound 的 JSON 并解释关键路径。
license: AGPL-3.0-only
---

# AD 关系采集与关键路径

适用版本：以 `pip:bloodhound`（bloodhound-python）1.7+ 为准；`bloodhound-python -h` 复核采集方法。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。准备域账号、域名与 DC。采集方法 `-c` 可选 `Default/DCOnly/All`；`All` 会做会话与本地管理员采集，噪声更大。输出目录要先建好，一次任务一个目录。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `-u user -p pass -d DOMAIN -ns DC_IP` | 凭据、域名、DNS |
| `-c All / DCOnly` | 采集范围 |
| `-dc DC_HOST` | 指定域控 |
| `--zip` | 打包成 zip 便于导入 |
| `-o OUTDIR` | 输出目录 |
| `-k --dns-tcp` | Kerberos 认证 / DNS over TCP |

```bash
bloodhound-python -u alice -p 'Passw0rd!' -d corp.example -ns 192.0.2.10 -c DCOnly --zip -o /work/run-001/bh
```

## 解释结果

产出 `users/groups/computers/domains/gpos/ous/containers` 等 JSON。导入后重点看 `Shortest Paths to Domain Admins`、`Kerberoastable Users`、`Unconstrained Delegation`、ACL 边（`GenericAll`/`WriteDacl`）。路径是可能性，需结合权限实际验证。

## 故障与停止

- `LDAP` 连接失败：核对 `-ns` 与 `-dc`、账号格式与时间偏差（Kerberos 需 5 分钟内）
- 采集不完整：换 `-c All` 或补 `--dns-tcp`，记录缺口
- 会话采集为空：说明采集时无活跃会话，属正常现象而非失败
