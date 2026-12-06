---
name: pymongo
description: 使用 PyMongo 连接 MongoDB 枚举库与集合、取样文档，验证未授权访问与数据敏感性；不做批量导出与写操作。
license: AGPL-3.0-only
---

# MongoDB 枚举与取样

适用版本：以 `pip:pymongo` 安装的 4.x 为准。 依据见 [固定版本来源](references/sources.md)。

## 调用准备

先读 [Artemis 调用约定](references/artemis.md)。确认连接串（含认证库 `authSource`）与是否需要 TLS。先 `server_info()` 与 `list_database_names()` 验证权限，再取样；大集合加 `limit`。

## 参数与示例

| 参数 | 选择依据 |
| --- | --- |
| `MongoClient(uri, serverSelectionTimeoutMS=5000)` | 建立连接 |
| `client.server_info()` | 版本与连通验证 |
| `list_database_names() / list_collection_names()` | 库表枚举 |
| `find_one() / find().limit(5)` | 取样 |
| `authSource=admin` | 认证库 |

```bash
python3 -c "from pymongo import MongoClient; c=MongoClient('mongodb://192.0.2.10:27017',serverSelectionTimeoutMS=5000); print(c.server_info()['version']); print(c.list_database_names())"
```

## 解释结果

`server_info()` 成功说明未授权或凭据有效；集合名与文档字段结构是敏感性判断依据。`_id` 与时间字段可用于判断数据活跃度。

## 故障与停止

- `ServerSelectionTimeoutError`：确认端口、bindIp 与网络可达性
- `Authentication failed`：核对 `authSource` 与认证机制（SCRAM）
- 查询很慢：加 `limit` 与投影，避免全表扫
