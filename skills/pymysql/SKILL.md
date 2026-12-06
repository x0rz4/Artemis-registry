---
name: pymysql
description: 使用 PyMySQL 连接 MySQL/MariaDB 执行只读查询，验证数据库暴露面与数据敏感性；写入与导出需单独授权。
license: AGPL-3.0-only
---

# MySQL 只读查询与枚举

适用版本：以 `pip:pymysql` 安装的 1.1.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认主机端口、账号与库名。先用 `SHOW DATABASES`/`SELECT VERSION()` 验证权限，再按需查询；大表查询加 `LIMIT`，避免拖垮实例。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `pymysql.connect(host,port,user,password,database)` | 建立连接 |
| `cursor.execute('SELECT VERSION()')` | 版本与连通验证 |
| `SHOW DATABASES / SHOW TABLES` | 库表枚举 |
| `SELECT ... LIMIT 5` | 取样而非全量 |
| `connect_timeout / read_timeout` | 超时控制 |

```bash
python3 -c "import pymysql; c=pymysql.connect(host='192.0.2.10',port=3306,user='app',password='p',connect_timeout=5); cur=c.cursor(); cur.execute('SELECT VERSION()'); print(cur.fetchone())"
```

## 解释结果

先看 `VERSION()` 与当前用户权限（`SHOW GRANTS`）。取样结果只保留字段名与少量脱敏行；不要把整表导出到报告。

## 故障与停止

- `Access denied`：核对账号、来源 IP 白名单与密码插件
- 连接超时：确认端口开放与防火墙，区分网络与认证问题
- 字符集乱码：显式 `charset='utf8mb4'`
