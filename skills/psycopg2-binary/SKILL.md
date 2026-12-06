---
name: psycopg2-binary
description: 使用 psycopg2 连接 PostgreSQL 执行只读查询与元数据枚举，验证数据库暴露面与数据敏感性；导出需单独授权。
license: AGPL-3.0-only
---

# PostgreSQL 只读查询与枚举

适用版本：以 `pip:psycopg2-binary` 安装的 2.9.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认主机端口、库名、账号与 SSL 要求。先 `SELECT version()` 与 `current_user` 验证，再查 `information_schema`；大表加 `LIMIT`。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `psycopg2.connect(host,port,dbname,user,password,connect_timeout=5)` | 建立连接 |
| `SELECT version(), current_user` | 版本与身份 |
| `information_schema.tables / columns` | 库表结构 |
| `SELECT ... LIMIT 5` | 取样 |
| `sslmode='require'` | 强制 TLS |

```bash
python3 -c "import psycopg2; c=psycopg2.connect(host='192.0.2.10',port=5432,dbname='app',user='app',password='p',connect_timeout=5); cur=c.cursor(); cur.execute('select version()'); print(cur.fetchone()[0])"
```

## 解释结果

`current_user` 与 `pg_roles` 的 `rolsuper` 决定权限级别；`information_schema` 给出表清单。只记录表名、字段名与少量脱敏样本。

## 故障与停止

- `password authentication failed`：核对 `pg_hba.conf` 允许的认证方式与密码
- `no pg_hba.conf entry`：来源 IP 未授权，记录为访问控制生效
- 连接超时：确认端口与网络策略
